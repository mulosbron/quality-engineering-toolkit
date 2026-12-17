# Reference 03 — Software Testing Fundamentals, V&V & Debugging

## 1. Core Principles of Software Testing
- **Definition:** Evaluating a software system to verify whether it meets specified technical and functional requirements and behaves as expected under defined conditions.
- **Exhaustive Testing Is Impossible:** Testing 100% of all inputs and paths is economically and practically impossible; testing must be risk-based, prioritized, and focused on high-impact areas.
- **Evolution of Testing:** Shifted from ad-hoc post-coding bug hunting to structured, phased lifecycle verification and validation.

## 2. Verification vs. Validation (V&V)
- **Verification ("Are we building the product right?"):** Confirms that the system is well-engineered, internally consistent, and conforms to technical specifications and design artifacts.
- **Validation ("Are we building the right product?"):** Confirms that the finished system satisfies actual user needs and business requirements in its intended environment.

## 3. IEEE Std 610.12 Defect Taxonomy
- **Error:** A human action (by developer, analyst, or architect) that produces an incorrect result.
- **Fault (Defect / Bug):** An incorrect step, process, or data definition embedded in a software artifact as a consequence of an error.
- **Failure:** The inability of a system or component to perform its required function within specified performance limits when executed.

## 4. Testing vs. Debugging
- **Testing:** Discovers the presence of failures and verifies compliance; can be planned, automated, and performed independently of coding.
- **Debugging:** Follows a successful test that uncovered a failure; isolates the underlying fault in source code and fixes it.
- **Three Debugging Strategies:**
  1. **Brute Force:** Heavy logging, memory dumps, and trace statements (broad, slow, used when clues are scarce).
  2. **Backtracking:** Reading source code backward from the failure symptom to the fault origin (effective in small/medium modules).
  3. **Cause Elimination:** Formulating hypotheses and using binary partitioning/controlled tests to prove or refute the root cause.

## 5. Who Performs Testing?
- Developers excel at **Unit Testing** (white-box) but suffer from confirmation bias on their own code.
- Independent QA engineers and peer reviewers provide objective **Integration, System, and Exploratory Testing**; end users/customers validate **Acceptance Testing**.
