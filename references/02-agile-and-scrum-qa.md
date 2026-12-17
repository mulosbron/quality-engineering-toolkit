# Reference 02 — Agile Software Development & Scrum QA

## 1. Why Software Projects Fail (Standish Group & Industry Findings)
- Historical Standish Group benchmarks across 40,000+ IT projects show a high rate of challenged or failed deliveries.
- **Primary Failure Drivers:** Lack of clear vision (26%), resistance to change (24%), planning errors (17%), wrong technology/architecture choices (10%), weak customer communication, and rigid traditional handoffs.

## 2. Traditional (Waterfall) vs. Agile
| Dimension | Traditional / Waterfall | Agile |
| :--- | :--- | :--- |
| Planning Horizon | Long-term, upfront fixed plan | Short-term, iterative adaptive planning |
| Requirements | Frozen early; late changes are costly | Embraces evolving requirements via backlog |
| Testing Timing | Concentrated at the end (late defect discovery) | Continuous every sprint (Shift-Left) |
| Customer Feedback | Major milestones / final delivery | Every sprint review / demo |

## 3. The Agile Umbrella & Scrum Model
- **Scrum Roles:**
  - **Product Owner (PO):** Owns Product Backlog, prioritizes by business value, risk, and time criticality, validates Sprint Review increments.
  - **Development Team:** Cross-functional, self-organizing builders and testers responsible for delivering a potentially shippable increment.
  - **Scrum Master:** Enforces Scrum practices, removes impediments, protects sprint focus.
- **Scrum Artifacts & Ceremonies:**
  - **Product Backlog & Sprint Backlog:** Prioritized user stories with testable acceptance criteria.
  - **Sprint (1–4 weeks, typically 2 weeks):** Time-boxed iteration; once Sprint Planning concludes, sprint scope is protected from mid-sprint churn.
  - **Planning Poker:** Collaborative relative estimation of user stories across the full team (including QA effort).
  - **Daily Stand-up & Scrum Board:** Daily synchronization on progress and blockers.
  - **Sprint Review (Demo) & Retrospective:** Stakeholder validation of working software plus continuous process/quality improvement.

## 4. QA Integration in Agile
- **Definition of Ready (DoR):** Every user story must have unambiguous, testable acceptance criteria before entering a sprint.
- **Definition of Done (DoD):** Code is never "Done" until unit tests, peer review, integration/regression tests, and acceptance verification pass within the sprint.
