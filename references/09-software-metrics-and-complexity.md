# Reference 09 — Software Metrics, Complexity & Maintainability

## 1. Purpose & Taxonomy of Software Metrics
Metrics provide objective numeric measurements to monitor project health, estimate resources, compare tools/methods, and pinpoint defects early.
- **Process Metrics:** Track effectiveness of engineering methods, tools, and workflows.
- **Product Quality Metrics:** Verify correctness and defect absence (defect density, failure rates).
- **Size Metrics:** Track actual vs. planned software size (`LOC`, `KLOC`, `NCNB`, `EXEC`).
- **Schedule, Cost & Resource Metrics:** Compare planned vs. actual person-hours and earned value.
- **Maintainability & Readability Metrics:** Enforce clean, understandable code structures.
- **Productivity Metrics:** Ratio of size or defects found per unit of person-time effort.

## 2. Maintainability & Readability Baselines
- Keep individual procedures/functions **<= 60 total lines**.
- Keep executable statements per procedure **<= 50 (`EXEC`)**.
- Maintain healthy documentation/comment density (classic readability rule targets generous explanatory comments on complex routines without commenting-out dead code).
- Minimize distance between variable assignment and usage; avoid overly long parameter lists or deeply nested blocks.

## 3. Traditional Code Metrics
- **Lines of Code (`LOC`):** Total line count including blank lines and comments.
- **Non-Comment Non-Blank (`NCNB`):** Source lines excluding blank lines and comments.
- **Executable Statements (`EXEC`):** Count of actual executable program statements.
  - *Example:* `IF X = 3 // Comment Line / Then / Y = 10` -> `4 LOC`, `3 NCNB`, `1 EXEC`.
- **Comment Percentage (`CP`):** `(Comment Lines / Total LOC) * 100`.
- **Cyclomatic Complexity (`CC`):** Measures the number of linearly independent paths through a module's control flow graph (`M = E - N + 2P`, or `1 + decision points`). Lower `CC` means higher readability and testability (`CC <= 10` recommended; `> 15` high defect risk).

## 4. Object-Oriented Metrics (Chidamber & Kemerer — CK Suite)
- **WMC (Weighted Methods per Class):** Sum of complexities of all methods in a class; high `WMC` signals a "God Class" hard to test and reuse.
- **DIT (Depth of Inheritance Tree):** Maximum inheritance path length from root class; deep trees (`> 5`) increase fragility and comprehension cost.
- **NOC (Number of Children):** Direct subclasses; high `NOC` increases reuse impact and regression risk on base-class changes.
- **CBO (Coupling Between Objects):** Number of other classes coupled to a class; high `CBO` hurts modularity and unit-test isolation.
- **RFC (Response For a Class):** Set of methods that can be executed in response to a message; higher `RFC` raises testing and debugging effort.
- **LCOM (Lack of Cohesion of Methods):** Measures whether class methods operate on shared instance attributes; high `LCOM` indicates a class should be split.
