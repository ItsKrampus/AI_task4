````
# Task 04 — README (Tasks 4.1 Mini Sudoku, 4.1 Logic Puzzle, 4.4 Bonus LP)

This submission includes solutions for:
- **Task 4.1 — Mini Sudoku (4x4) CSP**
- **Task 4.1 — Logic Puzzle (Model Checking / Enumeration)**
- **Task 4.4 — Bonus Linear Programming (SciPy linprog)**

---

## Files Included

### 1) `mini_sudoku.py`
**What it does**
- Generates a random **4x4 Sudoku** puzzle with **3–5 clues**
- Solves it using **backtracking** with **MRV (Minimum Remaining Values)** heuristic
- Prints:
  - `Initial Board:`
  - `Solved Board:`

**How to run**
```bash
python mini_sudoku.py
````

---

### 2) `logic_puzzle.py`

**What it does**

* Solves the logic puzzle by **enumerating all valid models**
* Adds constraints **one by one in the given order**
* Prints the number of models remaining after each constraint
* Stops once a **unique solution** is found and prints it

**How to run**

```bash
python logic_puzzle.py
```

---

### 3) `bonus.py` (Bonus)

**What it does**

* Solves the profit maximization linear programming problem using **SciPy** `linprog`
* Prints the optimal `x`, `y`, and the maximum profit

**How to run**

```bash
python bonus.py
```

---

## Requirements

* Python **3.9+** recommended
* **Only Task 4.4** requires SciPy:

```bash
pip install scipy
```

---

## Notes

* Tasks **4.1 (Sudoku + Logic Puzzle)** use only Python standard library (no installs needed).
* Task **4.4** uses `linprog`, which **minimizes** by default, so the code minimizes the negative objective to achieve maximization.

```
```
