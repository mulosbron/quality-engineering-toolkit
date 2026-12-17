# Reference 08 — Formal Review Techniques & Inspection Checklists

## 1. Purpose of Software Reviews
Reviews act as early **quality filters** across Analysis, Design, and Coding. A defect caught in review does not always mean a runtime crash—it includes any deviation from requirements, standards, or maintainability conventions—and is dramatically cheaper to fix than in testing or production.

## 2. Types of Software Reviews
- **Peer Review:** Colleagues at similar engineering levels review each other's work (e.g., structured pull request reviews).
- **Joint Review:** Developers and customers/stakeholders jointly review contractual, managerial, and technical deliverables at project milestones.
- **Formal Technical Review (FTR):** Structured, meeting-based engineering reviews in three distinct forms:
  1. **Audit:** Independent verification that a product, process, or set of activities conforms to specifications, standards, or contractual agreements.
  2. **Inspection:** Rigorous, checklist-driven examination to identify defects and standard deviations in a software artifact.
  3. **Walk-through:** Author-led presentation guiding peers through code or design to explain logic, gather feedback, and improve quality.

## 3. The 6-Stage Formal Technical Review (FTR) Process
1. **Planning:** Select artifacts, define procedures, assign roles (Moderator, Author, Reviewers, Scribe), and schedule meetings.
2. **Overview (Briefing):** Educate participants on artifact context, architecture, and review objectives.
3. **Individual Preparation:** Each reviewer independently studies the artifact against checklists and notes defects before the meeting.
4. **Group Meeting:** Consolidate individually found defects, log issues objectively without ego/defensiveness, and assign action items.
5. **Rework:** Author corrects all logged defects and updates affected documentation/tests.
6. **Follow-up:** Moderator verifies every action item is resolved and confirms exit criteria before sign-off.

## 4. Review Meeting Rules
- Plan every review with a strict agenda; keep participant count balanced (neither too small nor overcrowded).
- Focus on the artifact, not the author; state problems clearly, avoid unproductive debates, cover all risk areas, and record written minutes.

## 5. SDLC Inspection Checklists
Maintain phase-specific checklists across all 6 SDLC stages:
1. **System Engineering** (consistency, feasibility, V&V methods, subsystem interfaces, alternative evaluation)
2. **Software Project Planning**
3. **Software Design**
4. **Coding**
5. **Software Integration & Test**
6. **Maintenance**
