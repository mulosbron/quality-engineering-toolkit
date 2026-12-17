#!/usr/bin/env python3
"""
Greenfield Interrogation Tracker & Zero-Ambiguity Gate.
Initializes a 4-round discovery questionnaire ledger and verifies that ZERO open
or ambiguous questions remain before unlocking Greenfield SQA Blueprint generation.
Uses Python Standard Library only.
"""

import argparse
import datetime
import json
import sys
from pathlib import Path
from typing import Any, Dict, List


def build_default_ledger(project_name: str) -> Dict[str, Any]:
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    return {
        "project_name": project_name,
        "mode": "greenfield",
        "created_at": now,
        "rounds": [
            {
                "round_number": 1,
                "title": "Business Criticality, Quality Standards & Agile Governance",
                "owning_agents": ["quality-standards-architect", "agile-qa-coach"],
                "questions": [
                    {
                        "id": "R1-Q01",
                        "agent": "quality-standards-architect",
                        "domain": "Criticality",
                        "question": "What is the worst-case impact of a production defect (UX, financial, legal, data breach, or safety-critical)?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Quantify max tolerable downtime and financial loss per hour.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R1-Q02",
                        "agent": "quality-standards-architect",
                        "domain": "Quality Model",
                        "question": "Which quality model governs trade-offs (ISO 9126/25010, HP FURPS, IBM CUPRIMDSO) and what are the top 3 ranked attributes?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "If Reliability conflicts with Delivery Speed, which wins?",
                        "locked_decision": ""
                    },
                    {
                        "id": "R1-Q03",
                        "agent": "quality-standards-architect",
                        "domain": "Standards & Compliance",
                        "question": "Which standards/compliance regimes apply (IEEE 730 SQAP, IEEE 1012 SVVP, ISO 9001, GDPR, PCI-DSS, HIPAA, SOC 2)?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Are external audits required prior to launch?",
                        "locked_decision": ""
                    },
                    {
                        "id": "R1-Q04",
                        "agent": "agile-qa-coach",
                        "domain": "SDLC & Sprint Cadence",
                        "question": "Which SDLC/Agile methodology (Scrum, Kanban, XP, Hybrid), sprint length, and Definition of Ready/Done apply?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Are sprint scopes frozen after Sprint Planning?",
                        "locked_decision": ""
                    }
                ]
            },
            {
                "round_number": 2,
                "title": "Architecture, Platforms, Environments & Formal Technical Reviews",
                "owning_agents": ["web-mobile-qa-specialist", "code-review-inspector"],
                "questions": [
                    {
                        "id": "R2-Q01",
                        "agent": "web-mobile-qa-specialist",
                        "domain": "Web Compatibility",
                        "question": "What exact browsers, minimum versions, viewports, accessibility (WCAG), and localization rules apply (or N/A)?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "List exact browser versions and keyboard/form validation rules.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R2-Q02",
                        "agent": "web-mobile-qa-specialist",
                        "domain": "Mobile Matrix",
                        "question": "Is Mobile Native, Hybrid, or Mobile Web? Specify min iOS/Android versions, real device vs. emulator/simulator/cloud farm split (or N/A).",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Define offline, interrupt (calls/notifications), and low-battery behavior.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R2-Q03",
                        "agent": "code-review-inspector",
                        "domain": "Review Gates",
                        "question": "Which artifacts require Peer Review, Walk-through, Inspection, Audit, or Joint Review, and what is the PR approval/size policy?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Specify mandatory SDLC inspection checklists and linter/SAST blockers.",
                        "locked_decision": ""
                    }
                ]
            },
            {
                "round_number": 3,
                "title": "Test Strategy, Levels, Automation & Process Governance",
                "owning_agents": ["test-strategy-designer", "test-process-manager"],
                "questions": [
                    {
                        "id": "R3-Q01",
                        "agent": "test-strategy-designer",
                        "domain": "Automation & Methods",
                        "question": "What is the Manual vs. Automation split, and how are Black/White/Gray Box methods assigned across Unit, Integration, System, and Acceptance?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Define minimum code/branch coverage % and Top-Down vs. Bottom-Up integration.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R3-Q02",
                        "agent": "test-strategy-designer",
                        "domain": "Acceptance",
                        "question": "How will Alpha (internal) and Beta (external) acceptance testing be run, and what exact exit criteria promote Beta to GA?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Specify Beta cohort size, duration, and zero-P0 release rule.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R3-Q03",
                        "agent": "test-process-manager",
                        "domain": "Planning & Defect SLA",
                        "question": "Will you use a Master + Level Test Plans or Single Plan? Define test environments, test data/PII masking, and Blocker/Critical bug SLAs.",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Specify exact turnaround hours for P0/P1 defects.",
                        "locked_decision": ""
                    }
                ]
            },
            {
                "round_number": 4,
                "title": "Non-Functional SLAs, Security, Risk Register & Quantitative Metrics",
                "owning_agents": ["software-metrics-analyst", "test-process-manager"],
                "questions": [
                    {
                        "id": "R4-Q01",
                        "agent": "test-strategy-designer",
                        "domain": "NFR & Security",
                        "question": "Provide exact targets for Performance/Load (p95 latency, concurrency), Stress/Recovery (RTO/RPO), and Security (XSS, SQLi, Auth, OWASP).",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Never accept 'fast' or 'secure'—lock numeric latency and recovery minutes.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R4-Q02",
                        "agent": "software-metrics-analyst",
                        "domain": "Code & Quality Metrics",
                        "question": "Confirm blocking CI thresholds for LOC/function (<=60), EXEC (<=50), Comment %, Cyclomatic Complexity (<=10), CK OO metrics, Defect Density/KLOC, and MTTF.",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Mark each metric as CI-Blocking or Advisory.",
                        "locked_decision": ""
                    },
                    {
                        "id": "R4-Q03",
                        "agent": "test-process-manager",
                        "domain": "Risk Register",
                        "question": "What are the top 5 technical, schedule, vendor, and compliance risks, along with owners and contingency plans?",
                        "status": "OPEN",
                        "answer": "",
                        "follow_up_probe": "Score each risk by Likelihood (1-5) x Impact (1-5).",
                        "locked_decision": ""
                    }
                ]
            }
        ],
        "signoff": {
            "user_confirmed": False,
            "confirmed_at": None,
            "deferred_risk_notes": ""
        }
    }


def verify_ledger(ledger: Dict[str, Any]) -> int:
    open_items: List[str] = []
    empty_answers: List[str] = []
    total = 0

    for rnd in ledger.get("rounds", []):
        for q in rnd.get("questions", []):
            total += 1
            qid = q.get("id", "UNKNOWN")
            status = q.get("status", "OPEN")
            answer = (q.get("answer") or "").strip()
            if status in {"OPEN", "NEEDS_CLARIFICATION"}:
                open_items.append(f"{qid} ({q.get('domain')}): {status} — {q.get('question')}")
            if status == "CLOSED" and not answer:
                empty_answers.append(f"{qid}: marked CLOSED but answer is empty.")

    confirmed = bool(ledger.get("signoff", {}).get("user_confirmed", False))

    print(f"Project: {ledger.get('project_name', 'Unknown')}")
    print(f"Total Discovery Questions: {total}")
    print(f"Open / Unclear Questions : {len(open_items)}")
    print(f"Empty Closed Answers     : {len(empty_answers)}")
    print(f"User Sign-Off Confirmed  : {confirmed}")

    if open_items:
        print("\n[BLOCKED] Unresolved Questions Remaining:")
        for item in open_items:
            print(f"  - {item}")
    if empty_answers:
        print("\n[BLOCKED] Missing Answer Text:")
        for item in empty_answers:
            print(f"  - {item}")
    if not confirmed:
        print("\n[BLOCKED] signoff.user_confirmed is False. Obtain explicit user lock-in before generating the Blueprint.")

    if open_items or empty_answers or not confirmed:
        print("\nGATE STATUS: LOCKED (Do NOT generate Greenfield Blueprint yet.)")
        return 1

    print("\nGATE STATUS: UNLOCKED (Zero open questions. Ready to generate Greenfield SQA Blueprint.)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Manage and verify Greenfield Interrogation Ledger.")
    parser.add_argument("--init", help="Initialize a new interrogation ledger JSON file at this path.")
    parser.add_argument("--project", default="New Project", help="Project name when using --init.")
    parser.add_argument("--input", help="Path to an existing ledger JSON file to verify.")
    parser.add_argument("--verify", action="store_true", help="Verify zero open questions and user sign-off.")
    args = parser.parse_args()

    if args.init:
        ledger = build_default_ledger(args.project)
        out = Path(args.init)
        out.write_text(json.dumps(ledger, indent=2), encoding="utf-8")
        print(f"Initialized Greenfield interrogation ledger at {out} ({sum(len(r['questions']) for r in ledger['rounds'])} questions across 4 rounds).")
        return 0

    if args.verify and args.input:
        path = Path(args.input)
        if not path.exists():
            print(f"Error: file not found: {path}", file=sys.stderr)
            return 1
        ledger = json.loads(path.read_text(encoding="utf-8"))
        return verify_ledger(ledger)

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
