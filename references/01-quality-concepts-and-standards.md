# Reference 01 — Software Quality Concepts, Models & Standards

## 1. Definitions of Quality
- **Juran:** Fitness for intended use.
- **Crosby:** Conformance to requirements.
- **ISO 9000:** Degree to which a set of inherent characteristics fulfills requirements.
- **Perceived Quality Formula:** `Quality = Perceived Performance / Expectations`.
- **Software Engineering Reality:** Unlike physical products, software inevitably contains defects (deviations from real user requirements). Software quality measures the degree to which real requirements are satisfied across the full lifecycle.

## 2. Historical High-Cost Failure Lessons
- **Therac-25 Radiation Therapy Machine:** Race-condition/error-handling software flaw delivered lethal radiation doses despite displaying an error message.
- **Patriot Missile Defense System (1991):** Floating-point clock drift over continuous uptime caused interception failure.
- **Takeaway:** Defect remediation cost grows exponentially the later a defect is discovered (Requirements -> Design -> Code Review -> Testing -> Production).

## 3. Quality Control (QC) vs. Quality Assurance (QA)
- **Quality Control (QC):** Product-oriented, reactive activities designed to evaluate a built artifact and detect defects (e.g., testing, debugging).
- **Quality Assurance (QA):** Process-oriented, preventive, planned systemic activities providing confidence that the product will meet quality requirements (e.g., standards, audits, formal reviews, process improvement).

## 4. Quality Models & Criteria
- **ISO 9126 (6 Core Factors):** Functionality, Reliability, Usability, Efficiency, Maintainability, Portability.
- **HP FURPS:** Functionality, Usability, Reliability, Performance, Supportability.
- **IBM CUPRIMDSO:** Capability, Usability, Performance, Reliability, Installability, Maintainability, Documentation, Service, Overall.
- **Garvin's Dimensions:** Performance, Features, Reliability, Conformance, Durability, Serviceability, Aesthetics, Perceived Quality.

## 5. Cost of Quality (CoQ)
- **Prevention Costs:** Training, standards, design reviews, static analysis.
- **Appraisal Costs:** Inspections, testing, test automation, audits.
- **Internal Failure Costs:** Rework, debugging, re-testing before release.
- **External Failure Costs:** Production outages, hotfixes, SLA penalties, reputational/legal damage.

## 6. Formal IEEE & ISO Standards
- **ISO 9000 Family:** Quality management system standards ensuring repeatable, auditable processes.
- **IEEE Std 730-2002 — Software Quality Assurance Plan (SQAP):** Defines SQA purpose, management, documentation, standards/practices, reviews/audits, problem reporting/corrective action, tools, and risk management.
- **IEEE Std 1012-2004 — Software Verification & Validation Plan (SVVP):** Defines lifecycle V&V tasks, integrity levels (1–4), verification ("building the product right") vs. validation ("building the right product").

## 7. Baseline Product & Quality Metrics
- **Defect Density:** `Number of Defects / KLOC` (thousand lines of code).
- **MTTF (Mean Time To Failure):** Average operational time between system crashes/failures (critical in reliability/safety systems).
- **Customer Problem & Satisfaction Metrics:** Customer-reported defects per release and CSAT ratings (1–5 scale).
