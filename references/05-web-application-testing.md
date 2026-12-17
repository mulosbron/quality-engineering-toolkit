# Reference 05 — Web Application Testing

## 1. Web User Expectations
Users abandon slow or confusing web applications immediately. Core expectations include: **speed**, **security**, **frictionless onboarding/registration**, **intuitive navigation (don't make me think)**, **keyboard operability**, **clear actionable error messages**, and **relevant localized information**.

## 2. Core Web Test Dimensions
1. **Content Testing:** Detects structural/integrity issues, syntactic errors (spelling, broken formatting), and semantic errors (incorrect facts, legal/compliance violations, stale localized copy).
2. **Database Testing:** Verifies the full request -> query -> DB transaction -> response pipeline: CRUD accuracy, referential integrity, concurrency/locking, validation errors, and rollback safety.
3. **User Interface (UI) Testing:**
   - **Links:** Every internal, external, anchor, and navigation link resolves accurately with zero 404/broken targets.
   - **Forms:** Verify field widths/data types, max-length overflow warnings, logical field ordering, safe browser autofill handling, clean `Tab`/keyboard navigation order, and clear inline validation error messages.
4. **Usability Testing:** Measures effectiveness, efficiency, and user satisfaction within the real usage context (clarity, learnability, accessibility).
5. **Compatibility Testing:** Verifies consistent rendering and behavior across target Operating Systems, desktop/mobile browsers, viewport resolutions, and network conditions.
6. **Component-Level Testing:** Verifies individual web functions, widgets, and client/server modules in isolation.
7. **Web Security Testing:**
   - **Cross-Site Scripting (XSS):** Verify all user-supplied input is sanitized/escaped before DOM rendering.
   - **Injection (SQL / NoSQL / Command):** Enforce parameterized queries and strict server-side input validation.
   - **Authentication, Session & Access Control:** Verify HTTPS/TLS, CSRF protection, secure cookies, and least-privilege authorization.
8. **Web Performance & Recovery Testing:**
   - Does server response time degrade past SLA thresholds under load?
   - Does load degradation compromise security or data accuracy?
   - Does the system degrade gracefully or crash abruptly when capacity is exceeded, and how quickly does it recover online?
