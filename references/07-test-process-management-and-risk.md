# Reference 07 — Test Process Management, Defects & Risk

## 1. Testing Across SDLC Phases
- **Requirements Analysis:** Verify requirement correctness and testability; define verification methodology; create initial test strategy and test plan.
- **Design:** Author Acceptance, System, and Integration test procedures/cases; define Unit test strategy; prepare and validate test data; establish bug reporting structure.
- **Coding:** Monitor and audit unit test execution and code reviews; prepare Integration and System test environments.
- **Testing:** Execute Integration, System, and Acceptance tests; log defects, verify fixes, and run regression suites.
- **Maintenance:** Execute targeted and full regression tests on every patch or upgrade.

## 2. Test Planning Approaches
- **Approach 1 (Hierarchical):** One **Master Test Plan** plus dedicated level plans (Unit, Integration, System, Acceptance, plus Regression/Installation/Hardware plans as needed).
- **Approach 2 (Unified):** A single comprehensive Test Plan covering all test levels (common for smaller/focused projects).
- **Quality Criteria for a Test Plan:** Simple, complete, clear, current, and agreed upon by stakeholders.

## 3. Test Design & Execution
- **Test Environment Preparation:** Provision reproducible environments, emulators/simulators, debuggers, and clean test fixtures.
- **Test Case Form Essentials:** Test Case ID, Requirement Trace, Preconditions, Test Data, Step-by-Step Actions, Expected Result, Actual Result, Pass/Fail/Blocked Status.

## 4. Defect Management & Bug Lifecycle
- **Core Bug Report Fields:** Bug ID, Reporter, Report Date, Bug Title, Status, Assignee/Author, Environment, Severity/Priority, Description, Steps to Reproduce, Expected vs. Actual Behavior.
- **Standard Bug Lifecycle:** `New -> Assigned -> In Progress -> Fixed -> Retest -> Verified -> Closed` (or `Reopened` if retest fails; `Deferred` if explicitly postponed).

## 5. Test Summary Reporting & Risk Management
- **Test Summary Report:** Tracks planned vs. executed cases, pass/fail/blocked percentages, open defect distribution by severity, coverage gaps, and release recommendation.
- **Risk Management:** Identify technical, schedule, environment, dependency, and quality risks early; score each by **Likelihood x Impact** and assign an owner plus concrete mitigation and contingency plan.
