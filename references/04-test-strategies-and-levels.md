# Reference 04 — Test Strategies, Methods & Levels

## 1. Test Types: Manual vs. Automation
| Dimension | Automated Testing | Manual Testing |
| :--- | :--- | :--- |
| Execution Speed & Repeatability | Fast, repeatable across hundreds of runs | Slower; best for 1–2x or exploratory runs |
| Regression Efficiency | Essential for frequent changes & CI/CD | Error-prone and unsustainable at scale |
| Initial Cost | Higher upfront tooling & script cost | Lower initial setup cost |
| Best Fit | Unit, API, Smoke, Regression, Load | Exploratory, Usability, Ad-hoc UX checks |

## 2. Test Methods: Black Box, White Box & Gray Box
- **Black Box Testing:** Tests functionality from specifications without inspecting internal code. Catches missing/incorrect functions, interface errors, external DB/data-structure errors, behavior/performance defects, and initialization/termination errors.
- **White Box (Glass/Clear Box) Testing:** Inspects internal code structure and logic. Exercises all independent execution paths at least once, tests all logical decisions (true/false), exercises loops at boundaries, and validates internal data structures.
- **Gray Box Testing:** Combines functional specification testing with partial knowledge of internal architecture, database schemas, and API contracts.

## 3. Test Levels
1. **Unit Testing:** Verifies the smallest testable software component/module (predominantly White Box). Checks module interfaces, local data structures, boundary conditions (`min-1`, `min`, `max`, `max+1`), independent paths, and all error-handling paths.
2. **Integration Testing:** Verifies that individually tested units interact cleanly without interface, side-effect, or data-flow defects.
   - **Incremental Approaches:** **Top-Down Integration** (uses stubs) and **Bottom-Up Integration** (uses drivers).
   - **Regression Testing:** Re-runs selected/full suites whenever modules are added or modified to guarantee existing behavior did not break.
3. **System Testing:** Evaluates the complete, integrated system against functional and non-functional requirements:
   - **Performance & Load Testing:** Measures throughput and response times under expected workloads.
   - **Volume & Capacity Testing:** Tests behavior with massive data volumes and CPU/memory/disk limits.
   - **Stress Testing:** Pushes the system beyond normal operational capacity to observe breaking points and graceful degradation.
   - **Recovery & Fault-Tolerance Testing:** Forces crashes/outages to measure recovery time and self-healing capability.
   - **Security Testing:** Assesses risk exposure, access control, data protection, and vulnerability resistance.
   - **Portability & Usability Testing:** Verifies cross-environment deployment and user task effectiveness.
4. **Acceptance Testing:** Final validation before production release.
   - **Alpha Testing:** Controlled internal environment by internal stakeholders/users.
   - **Beta Testing:** Real-world external user environment under live conditions prior to General Availability (GA).
