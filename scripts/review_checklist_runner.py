#!/usr/bin/env python3
"""
Formal Technical Review (FTR) & SDLC Inspection Checklist Runner (Chapter 8).
Generates phase-specific inspection checklists and scores completed JSON checklists.
Uses Python Standard Library only.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

PHASE_CHECKLISTS: Dict[str, List[str]] = {
    "system_engineering": [
        "Are there any inconsistencies among system elements or requirements?",
        "Is the proposed system implementation technically feasible within constraints?",
        "Have clear Verification and Validation (V&V) methods been defined for system requirements?",
        "Are all subsystems, core components, and their interfaces unambiguously specified?",
        "Has the chosen development approach been documented alongside evaluated alternatives?"
    ],
    "project_planning": [
        "Are scope, milestones, effort estimates, and schedule baselines realistic and documented?",
        "Are SQA (IEEE 730) and V&V (IEEE 1012) activities budgeted in the project plan?",
        "Are project, technical, and third-party risks identified with owners and mitigations?",
        "Are team roles, review responsibilities, and escalation paths clearly assigned?"
    ],
    "design": [
        "Does the design trace 100% back to approved functional and non-functional requirements?",
        "Are module interfaces, data structures, and error-handling contracts explicitly defined?",
        "Is coupling minimized and cohesion maximized across modules/classes?",
        "Have security boundaries (authentication, authorization, input sanitization) been designed in?"
    ],
    "coding": [
        "Does the code adhere to project style, naming, and modular readability rules (<=60 LOC/fn)?",
        "Are all boundary conditions, null/empty inputs, and exception paths handled safely?",
        "Is the code free of hardcoded secrets, raw SQL concatenation, and unescaped XSS sinks?",
        "Are complex algorithms and non-obvious decisions clearly documented with comments?",
        "Have dead code, unused imports, and debug leftovers been removed?"
    ],
    "integration_test": [
        "Are unit, integration, regression, and system test cases mapped to requirements?",
        "Are test environments reproducible and test data free of unmasked production PII?",
        "Have all Blocker/Critical defects been verified closed with regression coverage?",
        "Are performance, load, recovery, and security test results documented against SLAs?"
    ],
    "maintenance": [
        "Are runbooks, monitoring alerts, and rollback procedures up to date?",
        "Does every maintenance patch trigger targeted and full regression verification?",
        "Are defect root causes and lessons learned fed back into inspection checklists?"
    ]
}

PHASE_DISPLAY = {
    "system_engineering": "System Engineering",
    "project_planning": "Software Project Planning",
    "design": "Software Design",
    "coding": "Coding",
    "integration_test": "Software Integration & Test",
    "maintenance": "Maintenance",
}


def generate_checklist(phase: str, review_type: str, artifact: str, out_path: Path) -> int:
    if phase not in PHASE_CHECKLISTS:
        print(f"Error: invalid phase '{phase}'. Choose from: {', '.join(PHASE_CHECKLISTS.keys())}", file=sys.stderr)
        return 1

    items = [
        {"id": f"CHK-{idx:02d}", "question": q, "decision": "PENDING", "notes": ""}
        for idx, q in enumerate(PHASE_CHECKLISTS[phase], start=1)
    ]
    doc = {
        "review_id": f"FTR-{phase.upper()}-001",
        "review_type": review_type,
        "sdlc_phase": PHASE_DISPLAY[phase],
        "artifact_reviewed": artifact,
        "participants": [
            {"name": "TBD", "role": "Moderator"},
            {"name": "TBD", "role": "Author"},
            {"name": "TBD", "role": "Reviewer"}
        ],
        "ftr_stages": {
            "planning": True,
            "overview": False,
            "individual_preparation": False,
            "group_meeting": False,
            "rework": False,
            "follow_up": False
        },
        "checklist_items": items
    }
    out_path.write_text(json.dumps(doc, indent=2), encoding="utf-8")
    print(f"Generated {PHASE_DISPLAY[phase]} checklist ({len(items)} items) at {out_path}")
    return 0


def score_checklist(path: Path) -> int:
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1
    doc = json.loads(path.read_text(encoding="utf-8"))
    items = doc.get("checklist_items", [])
    counts = {"PASS": 0, "FAIL": 0, "NA": 0, "PENDING": 0}
    for item in items:
        dec = item.get("decision", "PENDING")
        counts[dec] = counts.get(dec, 0) + 1

    applicable = counts["PASS"] + counts["FAIL"]
    pass_rate = round((counts["PASS"] / applicable) * 100, 2) if applicable else 0.0
    stages = doc.get("ftr_stages", {})
    completed_stages = sum(1 for v in stages.values() if v)

    print(f"Review ID      : {doc.get('review_id')}")
    print(f"SDLC Phase     : {doc.get('sdlc_phase')}")
    print(f"Review Type    : {doc.get('review_type')}")
    print(f"FTR Stages Done: {completed_stages}/6")
    print(f"Checklist Tally: PASS={counts['PASS']}, FAIL={counts['FAIL']}, NA={counts['NA']}, PENDING={counts['PENDING']}")
    print(f"Pass Rate      : {pass_rate}%")

    if counts["FAIL"] > 0 or counts["PENDING"] > 0:
        print("GATE VERDICT   : FAIL (Resolve all FAIL and PENDING checklist items before sign-off.)")
        return 1
    print("GATE VERDICT   : PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate and score Formal Technical Review checklists.")
    parser.add_argument("--phase", choices=list(PHASE_CHECKLISTS.keys()), help="SDLC phase for --generate.")
    parser.add_argument("--review-type", default="FTR - Inspection", help="Review type label.")
    parser.add_argument("--artifact", default="Target Artifact", help="Name/path of artifact being reviewed.")
    parser.add_argument("--generate", help="Output JSON path to generate a new checklist.")
    parser.add_argument("--score", help="Path to a completed checklist JSON file to score.")
    args = parser.parse_args()

    if args.generate:
        if not args.phase:
            print("Error: --phase is required when using --generate.", file=sys.stderr)
            return 1
        return generate_checklist(args.phase, args.review_type, args.artifact, Path(args.generate))

    if args.score:
        return score_checklist(Path(args.score))

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
