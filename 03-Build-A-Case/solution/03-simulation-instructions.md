# Exercise 3 — Construct and validate the simulation

The assistant drafted the code with the student's selected modelling approach: empirical invoice-level delay sampling by customer segment. The student runs the code locally, checks the validation tests and interprets the output. The code is not an already completed experiment.

## Student manual check
The student's initial answers were W1 closing cash 20,000, W2 closing cash 40,000, required credit 100,000 and outstanding receivables 100,000 DKK. In discussion, we corrected the credit requirement to zero because neither week-end balance is negative. The student confirmed proceeding to implementation. This example and the student's independent Excel forecast are the validation benchmarks.

## Run locally
Python standard library only; no extra packages required. From a cloned repository, open CMD in this solution directory and run:
```cmd
python liquidity_simulation.py --validate-only
python liquidity_simulation.py --trials 10000 --seed 42
```
If the four original case CSVs and script are in the same folder, add `--data-dir .` to both commands.

The first command validates the manual example, a beyond-horizon example and the deterministic Excel benchmark. The second runs the same checks, samples historical delays independently within each segment and verifies receipt reconciliation for every path. Results are saved under results/baseline_n10000_seed42/ (CSV, validation report and settings). Each path includes opening cash, all 13 weekly closing balances, minimum cash, required credit and later receipts. Actual outputs must come from the student's local run. Do not edit starting data.

## Method and limitations
The model uses Python's random.Random and random.choice rather than NumPy, avoiding package installation. Historical observations have equal sampling weight within their segment. This preserves invoice-level probabilities while using actual future amounts. Cash balances are measured before financing at week-end. No interest, default or intraperiod liquidity is modelled. Invoices with simulated payment dates beyond week 13 are counted as later receipts, not as forecast cash inflows. The remaining risk metrics and stress testing are the next exercises.
