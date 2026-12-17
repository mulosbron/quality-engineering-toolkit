# Quality Engineering Toolkit: SQA & Software Testing

A production-ready, fully English multi-agent skillset for **Software Quality Assurance (SQA)** and **Software Testing**, engineered for two core workflows:

1. **Mode A: Greenfield Project Deep Interrogation & Blueprinting:** Relentlessly interviews the user across 4 structured rounds (spanning all 7 SQA domains) until **zero open questions or hidden assumptions** remain, then produces a locked SQA & Testing Blueprint (SQAP, SVVP, Master Test Plan, Test Strategy, Review Gates, Risk Register, and Metrics Policy).
2. **Mode B: Existing Project Parallel Subagent Audit:** Dispatches **7 specialist subagents in parallel** alongside deterministic Python analysis scripts to inspect an existing codebase, deduplicate findings, compute a weighted Quality Readiness Score (0–100), and generate an **Executive QA Audit Report**.

---

## Directory Structure

```text
quality-engineering-toolkit/
  SKILL.md                                    # Master orchestrator rules & dual-mode routing
  README.md                                   # Documentation, usage guide & CLI examples
  agents/
    quality-standards-architect.md            # ISO 9000/9126, FURPS, CUPRIMDSO, CoQ, IEEE 730/1012
    agile-qa-coach.md                         # Traditional vs Agile/Scrum QA, Shift-Left, Debugging
    test-strategy-designer.md                 # Manual/Auto, Black/White/Gray Box, Unit/Int/Sys/Acc
    web-mobile-qa-specialist.md               # Web UI/DB/Content/Sec/Perf & Mobile Native/Hybrid/Web
    test-process-manager.md                   # Test Planning, Cases, Bug Lifecycle, Reporting, Risk
    code-review-inspector.md                  # Peer/Joint/FTR (Audit/Inspection/Walk-through), Checklists
    software-metrics-analyst.md               # LOC, NCNB, EXEC, CP, Cyclomatic Complexity, CK OO, MTTF
    qa-report-synthesizer.md                  # Parallel Subagent Merger & Executive Report Generator
  references/
    01-quality-concepts-and-standards.md      # Quality definitions, models, CoQ, V&V, IEEE 730/1012
    02-agile-and-scrum-qa.md                  # Project failure factors, Waterfall vs Agile, Scrum QA
    03-testing-fundamentals-and-vv.md         # Testing objectives, V&V, Error/Fault/Failure, Debugging
    04-test-strategies-and-levels.md          # Types, Methods (Black/White/Gray), Levels & System NFRs
    05-web-application-testing.md             # Content, DB, UI/Forms/Links, Usability, Security, Load
    06-mobile-application-testing.md          # Platforms, Native/Hybrid/Web, Emulators/Simulators/Cloud
    07-test-process-management-and-risk.md    # SDLC Testing, Plans, Test Cases, Bug Lifecycle, Risks
    08-formal-review-techniques.md            # Peer/Joint/FTR 6-step process & SDLC Inspection Checklists
    09-software-metrics-and-complexity.md     # Product/Process/Size/Maintainability, CC & CK OO Metrics
  tools/
    interrogation-questionnaire.schema.json   # Greenfield zero-ambiguity Q&A tracking schema
    agent-audit-finding.schema.json           # Standardized parallel subagent audit finding contract
    test-case-and-bug.schema.json             # Test Case Form & Bug Report Lifecycle schema
    sqap-svvp-plan.schema.json                # IEEE 730 SQAP & IEEE 1012 SVVP structured schema
    review-checklist.schema.json              # 6-phase FTR & SDLC inspection checklist schema
  scripts/
    metrics_calculator.py                     # Static analyzer: LOC, NCNB, EXEC, CP, CC & OO metrics
    interrogation_tracker.py                  # Validates Greenfield Q&A closure (0 open items gate)
    review_checklist_runner.py                # Generates & scores SDLC inspection checklists
    report_aggregator.py                      # Merges parallel subagent JSONs into Executive QA Report
```

---

## Quick Start

### Mode A: Greenfield Project (Relentless Interrogation)
Prompt your orchestrator agent with `skill.md` loaded:
> "Use `quality-engineering-toolkit` in **Greenfield Mode**. We are building a new fintech mobile + web wallet from scratch. Start Round 1 interrogation and do not produce the final blueprint until all open questions are closed."

Validate your interrogation ledger before locking the blueprint:
```bash
python3 scripts/interrogation_tracker.py --init ledger.json
python3 scripts/interrogation_tracker.py --input ledger.json --verify
```

### Mode B: Existing Project (Parallel Subagent Audit)
Prompt your orchestrator agent with `skill.md` loaded:
> "Use `quality-engineering-toolkit` in **Parallel Audit Mode** on `./my-repo`. Run `metrics_calculator.py`, dispatch all 7 specialist agents in parallel, and synthesize the Executive QA Audit Report."

Run the bundled scripts directly from CLI:
```bash
# 1. Calculate static code & complexity metrics
python3 scripts/metrics_calculator.py --target ./src --output metrics.json

# 2. Generate or score an SDLC Formal Technical Review checklist
python3 scripts/review_checklist_runner.py --phase coding --generate coding_checklist.json
python3 scripts/review_checklist_runner.py --score coding_checklist.json

# 3. Aggregate parallel subagent JSON findings into a scored Executive QA Report
python3 scripts/report_aggregator.py \
  --findings-dir ./audit_findings \
  --metrics metrics.json \
  --project "MyProject" \
  --output executive_qa_report.md
```

---

## Requirements
- **Python 3.8+** (all scripts in `scripts/` use the Python Standard Library only, with zero external `pip` dependencies).
- Compatible with any multi-agent runtime supporting Markdown skill instructions, JSON schemas, and parallel subagent delegation.
