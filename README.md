# LP-3 Practical Exam Codes (DAA, ML, Blockchain)

Ready-to-run Python and Solidity implementations for the **LP-III Practical Exam**, tested for Ubuntu terminal execution.

## One-Command Interactive Menu (Recommended for Exam)

Run this single `curl` command on your Ubuntu terminal to choose a category (`DAA`, `ML`, `BT`, or `All`), select a program number, print the full copy-pasteable code (and save the file locally), and get the single execution command plus `Notes/Input`:

```bash
curl -sL harsh080705.github.io/LP-3/go | bash
```

*(Backup URL if GitHub Pages is blocked: `curl -sL github.com/harsh080705/LP-3/raw/main/go | bash`)*

## Sequential File List

| # | Subject | Topic | File |
|---|---|---|---|
| 01 | DAA | Fibonacci (Iterative & Recursive) | `01_daa_fibonacci.py` |
| 02 | DAA | Huffman Encoding (Greedy) | `02_daa_huffman.py` |
| 03 | DAA | Fractional Knapsack (Greedy) | `03_daa_fractional_knapsack.py` |
| 04 | DAA | 8 Queens with First Queen Placed | `04_daa_n_queens.py` |
| 05 | ML | Uber Fare Prediction | `05_ml_uber_fare.py` |
| 06 | ML | KNN on `diabetes.csv` | `06_ml_knn_diabetes.py` |
| 07 | ML | K-Means Clustering on `sales_data_sample.csv` | `07_ml_kmeans_sales.py` |
| 08 | ML | Gradient Descent (`y = (x + 3)^2`) | `08_ml_gradient_descent.py` |
| 09 | BT | Student Data Smart Contract (Solidity) | `09_bt_student_data.sol` |
| 10 | BT | MetaMask Notes & Blockchain Survey Report | `10_bt_notes_and_survey.md` |

---

## Ubuntu Terminal Quick Setup (For ML Programs)

DAA programs (`01`–`04`) use only Python standard library (`python3` works out of the box).
For ML programs (`05`–`08`), if `numpy`, `pandas`, `matplotlib`, `seaborn`, or `scikit-learn` are missing on the exam PC:

```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/setup_ubuntu.sh && bash setup_ubuntu.sh
```

If `setup_ubuntu.sh` created `.venv`, activate it before running ML scripts:

```bash
source .venv/bin/activate
```

---

## Ubuntu `curl` Commands to Download & Run Each Program

> Note: Using `curl -sLO <url> && python3 <file>` keeps `stdin` connected to your keyboard so `input()` prompts work properly (piping `curl ... | python3` breaks `input()`).

### DAA 1 — Fibonacci
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/01_daa_fibonacci.py && python3 01_daa_fibonacci.py
```
- Sample input: `6` -> Iterative: `8 | steps: 7`, Recursive: `8 | calls: 25`

### DAA 2 — Huffman Encoding
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/02_daa_huffman.py && python3 02_daa_huffman.py
```
- Sample input:
  - Characters: `a b c d e f`
  - Frequencies: `5 9 12 13 16 45`

### DAA 3 — Fractional Knapsack
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/03_daa_fractional_knapsack.py && python3 03_daa_fractional_knapsack.py
```
- Sample input: `3`, then `60 10`, `100 20`, `120 30`, capacity `50` -> `240.0`

### DAA 4 — 8 Queens
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/04_daa_n_queens.py && python3 04_daa_n_queens.py
```
- Sample input: row `0`, col `0`

### ML 1 — Uber Fare Prediction
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/05_ml_uber_fare.py && python3 05_ml_uber_fare.py
```
- Auto-searches current folder, `~/Desktop`, `~/Downloads`, `~/Documents`, `~/datasets`, or pass path: `python3 05_ml_uber_fare.py /path/to/uber.csv`

### ML 2 — KNN on Diabetes
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/06_ml_knn_diabetes.py && python3 06_ml_knn_diabetes.py
```
- Auto-searches for `diabetes.csv` or pass path: `python3 06_ml_knn_diabetes.py /path/to/diabetes.csv`

### ML 3 — K-Means Clustering on Sales Data
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/07_ml_kmeans_sales.py && python3 07_ml_kmeans_sales.py
```
- Prints WCSS table and plots elbow curve, then prompts for `K` (typically `3` or `4`).

### ML 4 — Gradient Descent
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/08_ml_gradient_descent.py && python3 08_ml_gradient_descent.py
```
- Expected output: `x ≈ -2.999995`, `y ≈ 0`, `62` iterations.

### BT 3 — Solidity Smart Contract (Fetch to terminal / open in Remix)
```bash
curl -sLO https://raw.githubusercontent.com/harsh080705/LP-3/main/09_bt_student_data.sol && cat 09_bt_student_data.sol
```

### BT 1, 2, 4 — Notes & Survey Report
```bash
curl -sL https://raw.githubusercontent.com/harsh080705/LP-3/main/10_bt_notes_and_survey.md
```

---

## Download Everything at Once
```bash
git clone https://github.com/harsh080705/LP-3.git && cd LP-3
```
