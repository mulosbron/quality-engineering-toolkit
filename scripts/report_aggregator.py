#!/usr/bin/env python3
"""
Parallel Subagent QA Audit Report Aggregator.
Ingests JSON finding files emitted by parallel specialist agents (conforming to
tools/agent-audit-finding.schema.json) plus optional metrics_calculator.py output,
deduplicates overlapping findings, computes a weighted Quality Readiness Score (0-100),
and generates an Executive QA Audit Report in Markdown.
Uses Python Standard Library only.
"""

import argparse
import datetime
import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SEVERITY_ORDER = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
SEVERITY_PENALTY = {"P0": 25, "P1": 10, "P2": 4, "P3": 1}


def load_findings(findings_dir: Path) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    agent_reports: List[Dict[str, Any]] = []
    raw_findings: List[Dict[str, Any]] = []

    for json_file in sorted(findings_dir.glob("*.json")):
        data = json.loads(json_file.read_text(encoding="utf-8"))
        if "agent_id" not in data or "findings" not in data:
            continue
        agent_reports.append(data)
        for f in data.get("findings", []):
            enriched = dict(f)
            enriched["reported_by"] = [data["agent_id"]]
            raw_findings.append(enriched)

    return agent_reports, raw_findings


def deduplicate_findings(raw_findings: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    deduped: Dict[Tuple[str, str, str], Dict[str, Any]] = {}
    for f in raw_findings:
        ev = f.get("evidence", {})
        key = (
            (ev.get("file_path") or "").strip().lower(),
            (ev.get("line_range") or "").strip().lower(),
            (f.get("title") or "").strip().lower(),
        )
        if key in deduped:
            existing = deduped[key]
            for agent in f.get("reported_by", []):
                if agent not in existing["reported_by"]:
                    existing["reported_by"].append(agent)
            # Keep stricter severity
            if SEVERITY_ORDER.get(f["severity"], 9) < SEVERITY_ORDER.get(existing["severity"], 9):
                existing["severity"] = f["severity"]
        else:
            deduped[key] = f

    return sorted(
        deduped.values(),
        key=lambda x: (SEVERITY_ORDER.get(x.get("severity", "P3"), 9), x.get("id", ""))
    )


def compute_score_and_verdict(agent_reports: List[Dict[str, Any]], findings: List[Dict[str, Any]]) -> Tuple[float, str]:
    active_scores = [r["domain_score"] for r in agent_reports if r.get("status") != "NOT_APPLICABLE" and "domain_score" in r]
    if active_scores:
        base_score = sum(active_scores) / len(active_scores)
    else:
        penalty = sum(SEVERITY_PENALTY.get(f.get("severity", "P3"), 1) for f in findings)
        base_score = max(0.0, 100.0 - penalty)

    score = round(max(0.0, min(100.0, base_score)), 1)
    p0_count = sum(1 for f in findings if f.get("severity") == "P0")

    if p0_count > 0 or score < 65.0:
        verdict = "FAIL — BLOCK RELEASE"
    elif score < 85.0:
        verdict = "CONDITIONAL PASS — TIME-BOUND REMEDIATION REQUIRED"
    else:
        verdict = "PASS — READY FOR RELEASE"

    return score, verdict


def render_markdown(
    project_name: str,
    agent_reports: List[Dict[str, Any]],
    findings: List[Dict[str, Any]],
    metrics: Optional[Dict[str, Any]],
    score: float,
    verdict: str,
) -> str:
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    sev_counts = {s: sum(1 for f in findings if f.get("severity") == s) for s in ["P0", "P1", "P2", "P3"]}

    lines: List[str] = [
        f"# Executive QA Audit Report — {project_name}",
        "",
        f"- **Generated:** {now}",
        f"- **Quality Readiness Score:** **{score} / 100**",
        f"- **Release Gate Verdict:** **{verdict}**",
        f"- **Deduplicated Findings:** P0={sev_counts['P0']} | P1={sev_counts['P1']} | P2={sev_counts['P2']} | P3={sev_counts['P3']} (Total: {len(findings)})",
        "",
        "## 1. Parallel Subagent Domain Scorecard",
        "",
        "| Agent | Domain | Status | Score | Findings |",
        "| :--- | :--- | :--- | :---: | :---: |",
    ]

    for r in agent_reports:
        lines.append(
            f"| `{r['agent_id']}` | {r.get('domain', '-')} | {r.get('status', '-')} | {r.get('domain_score', '-')} | {len(r.get('findings', []))} |"
        )

    if metrics and "summary" in metrics:
        ms = metrics["summary"]
        lines.extend([
            "",
            "## 2. Static Software Metrics Snapshot",
            "",
            f"- **Files Scanned:** {ms.get('files_scanned', 0)}",
            f"- **Total Size:** {ms.get('total_loc', 0)} LOC ({ms.get('total_kloc', 0)} KLOC) | **NCNB:** {ms.get('total_ncnb', 0)} | **EXEC (est.):** {ms.get('total_exec_estimate', 0)}",
            f"- **Overall Comment Percentage:** {ms.get('overall_comment_pct', 0)}%",
            f"- **Metric Threshold Violations:** {ms.get('violation_count', 0)}",
        ])

    lines.extend(["", "## 3. Prioritized Remediation Roadmap", ""])
    for sev, heading in [
        ("P0", "### P0 — Release Blockers (Fix Immediately)"),
        ("P1", "### P1 — High Risk (Fix This Sprint)"),
        ("P2", "### P2 — Medium Risk (Schedule Next Sprint)"),
        ("P3", "### P3 — Low / Hygiene (Backlog)"),
    ]:
        bucket = [f for f in findings if f.get("severity") == sev]
        lines.append(heading)
        if not bucket:
            lines.append("- None.")
        else:
            for f in bucket:
                ev = f.get("evidence", {})
                loc_str = ev.get("file_path", "N/A")
                if ev.get("line_range"):
                    loc_str += f":{ev['line_range']}"
                agents_str = ", ".join(f.get("reported_by", []))
                lines.append(
                    f"- **[{f.get('id')}] {f.get('title')}** (`{loc_str}` | Effort: {f.get('effort', 'M')} | Agents: `{agents_str}`)\n"
                    f"  - *Evidence:* {ev.get('detail', '')}\n"
                    f"  - *Standard:* {f.get('standard_ref', '')}\n"
                    f"  - *Remediation:* {f.get('recommendation', '')}"
                )
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Aggregate parallel subagent QA audit JSONs into an Executive Report.")
    parser.add_argument("--findings-dir", required=True, help="Directory containing subagent JSON finding files.")
    parser.add_argument("--metrics", help="Optional path to metrics_calculator.py JSON output.")
    parser.add_argument("--project", default="Target Project", help="Project name for report title.")
    parser.add_argument("--output", required=True, help="Output Markdown path for the Executive QA Report.")
    args = parser.parse_args()

    fdir = Path(args.findings_dir)
    if not fdir.is_dir():
        print(f"Error: findings directory not found: {fdir}", file=sys.stderr)
        return 1

    agent_reports, raw_findings = load_findings(fdir)
    if not agent_reports:
        print(f"Error: no valid subagent JSON files found in {fdir}", file=sys.stderr)
        return 1

    deduped = deduplicate_findings(raw_findings)
    metrics = json.loads(Path(args.metrics).read_text(encoding="utf-8")) if args.metrics and Path(args.metrics).exists() else None
    score, verdict = compute_score_and_verdict(agent_reports, deduped)
    md = render_markdown(args.project, agent_reports, deduped, metrics, score, verdict)

    out_path = Path(args.output)
    out_path.write_text(md, encoding="utf-8")
    print(f"Executive QA Report generated at {out_path} | Score: {score}/100 | Verdict: {verdict}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
