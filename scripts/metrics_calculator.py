#!/usr/bin/env python3
"""
Static Software Metrics & Complexity Calculator (Chapter 9 & Chapter 1).
Computes Traditional Metrics (LOC, NCNB, EXEC, Comment Percentage, Cyclomatic Complexity)
and Object-Oriented Chidamber & Kemerer (CK) estimates (WMC, DIT, NOC, CBO).
Uses Python Standard Library only.
"""

import argparse
import ast
import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List

SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cs", ".go", ".cpp", ".c", ".h", ".rb", ".php"
}
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build", ".next", "target"}

BRANCH_REGEX = re.compile(
    r"\b(if|elif|else\s+if|for|while|case|catch|except|&&|\|\||\?)\b"
)


def is_comment_line(line: str, ext: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if ext in {".py", ".rb"}:
        return stripped.startswith("#")
    return stripped.startswith("//") or stripped.startswith("/*") or stripped.startswith("*") or stripped.startswith("*/")


def compute_python_ast_metrics(source: str, rel_path: str) -> Dict[str, Any]:
    functions: List[Dict[str, Any]] = []
    classes: List[Dict[str, Any]] = []
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return {"functions": [], "classes": [], "parse_error": True}

    branch_nodes = (
        ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler,
        ast.With, ast.AsyncWith, ast.Assert, ast.comprehension
    )

    def node_cc(node: ast.AST) -> int:
        cc = 1
        for child in ast.walk(node):
            if isinstance(child, branch_nodes):
                cc += 1
            elif isinstance(child, ast.BoolOp):
                cc += max(0, len(child.values) - 1)
            elif isinstance(child, ast.IfExp):
                cc += 1
        return cc

    def count_exec_stmts(node: ast.AST) -> int:
        count = 0
        for child in ast.walk(node):
            if isinstance(child, ast.stmt) and not isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                # Exclude standalone docstring expressions
                if isinstance(child, ast.Expr) and isinstance(child.value, ast.Constant) and isinstance(child.value.value, str):
                    continue
                count += 1
        return count

    class_bases: Dict[str, List[str]] = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            start = getattr(node, "lineno", 0)
            end = getattr(node, "end_lineno", start)
            loc = max(1, end - start + 1)
            exec_stmts = count_exec_stmts(node)
            cc = node_cc(node)
            functions.append({
                "name": node.name,
                "file": rel_path,
                "line_start": start,
                "line_end": end,
                "loc": loc,
                "exec": exec_stmts,
                "cc": cc,
            })
        elif isinstance(node, ast.ClassDef):
            bases = [ast.unparse(b) if hasattr(ast, "unparse") else getattr(b, "id", "base") for b in node.bases]
            class_bases[node.name] = bases
            methods = [n for n in node.body if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]
            wmc = sum(node_cc(m) for m in methods)
            # Estimate CBO via unique external attribute/name references inside class
            refs = set()
            for child in ast.walk(node):
                if isinstance(child, ast.Name) and child.id not in {"self", "cls", node.name}:
                    refs.add(child.id)
            classes.append({
                "name": node.name,
                "file": rel_path,
                "method_count": len(methods),
                "wmc": wmc,
                "dit_estimate": 1 + len(bases) if bases else 0,
                "cbo_estimate": len(refs),
                "bases": bases,
            })

    # Compute NOC (Number of Children) within file
    for cls in classes:
        cls["noc_in_file"] = sum(1 for other_bases in class_bases.values() if cls["name"] in other_bases)

    return {"functions": functions, "classes": classes, "parse_error": False}


def analyze_file(path: Path, root: Path) -> Dict[str, Any]:
    rel_path = str(path.relative_to(root))
    ext = path.suffix.lower()
    try:
        content = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return {}

    lines = content.splitlines()
    loc = len(lines)
    blank_lines = sum(1 for l in lines if not l.strip())
    comment_lines = sum(1 for l in lines if is_comment_line(l, ext))
    ncnb = max(0, loc - blank_lines - comment_lines)
    comment_pct = round((comment_lines / loc) * 100, 2) if loc > 0 else 0.0

    result: Dict[str, Any] = {
        "file": rel_path,
        "extension": ext,
        "loc": loc,
        "ncnb": ncnb,
        "comment_lines": comment_lines,
        "comment_pct": comment_pct,
        "exec_estimate": 0,
        "max_cc": 1,
        "functions": [],
        "classes": [],
    }

    if ext == ".py":
        ast_data = compute_python_ast_metrics(content, rel_path)
        result["functions"] = ast_data["functions"]
        result["classes"] = ast_data["classes"]
        result["exec_estimate"] = sum(f["exec"] for f in ast_data["functions"]) or ncnb
        result["max_cc"] = max((f["cc"] for f in ast_data["functions"]), default=1)
    else:
        # Heuristic for non-Python languages
        exec_est = sum(1 for l in lines if l.strip() and not is_comment_line(l, ext) and l.strip() not in {"{", "}", ");"})
        branch_hits = len(BRANCH_REGEX.findall(content))
        result["exec_estimate"] = exec_est
        result["max_cc"] = 1 + branch_hits

    return result


def scan_target(target: Path, max_func_loc: int, max_func_exec: int, max_cc: int, min_cp: float) -> Dict[str, Any]:
    file_reports: List[Dict[str, Any]] = []
    all_functions: List[Dict[str, Any]] = []
    all_classes: List[Dict[str, Any]] = []
    violations: List[Dict[str, Any]] = []

    if target.is_file():
        files = [target]
        root = target.parent
    else:
        root = target
        files = []
        for dirpath, dirnames, filenames in os.walk(target):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
            for fn in sorted(filenames):
                p = Path(dirpath) / fn
                if p.suffix.lower() in SUPPORTED_EXTENSIONS:
                    files.append(p)

    for p in files:
        rep = analyze_file(p, root)
        if not rep:
            continue
        file_reports.append(rep)
        all_functions.extend(rep["functions"])
        all_classes.extend(rep["classes"])

        if rep["loc"] >= 30 and rep["comment_pct"] < min_cp:
            violations.append({
                "type": "LOW_COMMENT_PERCENTAGE",
                "severity": "P3",
                "file": rep["file"],
                "detail": f"Comment percentage is {rep['comment_pct']}% (threshold: >= {min_cp}%).",
            })

        for fn in rep["functions"]:
            if fn["loc"] > max_func_loc:
                violations.append({
                    "type": "FUNCTION_LOC_EXCEEDED",
                    "severity": "P2",
                    "file": fn["file"],
                    "symbol": fn["name"],
                    "line": fn["line_start"],
                    "detail": f"Function '{fn['name']}' has {fn['loc']} LOC (threshold: <= {max_func_loc}).",
                })
            if fn["exec"] > max_func_exec:
                violations.append({
                    "type": "FUNCTION_EXEC_EXCEEDED",
                    "severity": "P2",
                    "file": fn["file"],
                    "symbol": fn["name"],
                    "line": fn["line_start"],
                    "detail": f"Function '{fn['name']}' has {fn['exec']} executable statements (threshold: <= {max_func_exec}).",
                })
            if fn["cc"] > max_cc:
                sev = "P1" if fn["cc"] > max_cc + 5 else "P2"
                violations.append({
                    "type": "HIGH_CYCLOMATIC_COMPLEXITY",
                    "severity": sev,
                    "file": fn["file"],
                    "symbol": fn["name"],
                    "line": fn["line_start"],
                    "detail": f"Function '{fn['name']}' has Cyclomatic Complexity {fn['cc']} (threshold: <= {max_cc}).",
                })

    total_loc = sum(f["loc"] for f in file_reports)
    total_ncnb = sum(f["ncnb"] for f in file_reports)
    total_comments = sum(f["comment_lines"] for f in file_reports)
    total_exec = sum(f["exec_estimate"] for f in file_reports)
    avg_cp = round((total_comments / total_loc) * 100, 2) if total_loc else 0.0

    top_complex_functions = sorted(all_functions, key=lambda x: x["cc"], reverse=True)[:10]

    return {
        "summary": {
            "target": str(target),
            "files_scanned": len(file_reports),
            "total_loc": total_loc,
            "total_kloc": round(total_loc / 1000.0, 3),
            "total_ncnb": total_ncnb,
            "total_exec_estimate": total_exec,
            "overall_comment_pct": avg_cp,
            "total_functions_parsed": len(all_functions),
            "total_classes_parsed": len(all_classes),
            "violation_count": len(violations),
        },
        "thresholds": {
            "max_function_loc": max_func_loc,
            "max_function_exec": max_func_exec,
            "max_cyclomatic_complexity": max_cc,
            "min_comment_pct": min_cp,
        },
        "top_complex_functions": top_complex_functions,
        "oo_class_metrics": all_classes,
        "violations": violations,
        "files": [
            {k: v for k, v in f.items() if k not in {"functions", "classes"}}
            for f in file_reports
        ],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute software size, complexity, and OO metrics.")
    parser.add_argument("--target", required=True, help="Target file or directory to scan.")
    parser.add_argument("--output", help="Optional path to write JSON report.")
    parser.add_argument("--max-func-loc", type=int, default=60, help="Max lines per function (default: 60).")
    parser.add_argument("--max-func-exec", type=int, default=50, help="Max executable statements per function (default: 50).")
    parser.add_argument("--max-cc", type=int, default=10, help="Max Cyclomatic Complexity per function (default: 10).")
    parser.add_argument("--min-cp", type=float, default=15.0, help="Min comment percentage warning threshold (default: 15.0).")
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"Error: target path does not exist: {target}", file=sys.stderr)
        return 1

    report = scan_target(target, args.max_func_loc, args.max_func_exec, args.max_cc, args.min_cp)
    rendered = json.dumps(report, indent=2)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
        print(f"Metrics report written to {args.output} ({report['summary']['files_scanned']} files, {report['summary']['violation_count']} violations).")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
