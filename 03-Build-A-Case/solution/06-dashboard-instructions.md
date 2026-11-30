# Exercise 6 — Interactive liquidity dashboard

The assistant drafted the Python dashboard using the student's existing baseline and stress-test outputs. It does not generate new simulation results. The dashboard calculates the risk measures directly from the 40,000 original paths and reconstructs the original deterministic forecast from starter data.

## Run locally
From the directory containing dashboard.py, liquidity_simulation.py, the starting CSVs (or the repository case directory) and results:
```cmd
python dashboard.py --check
python -m pip install -r requirements-dashboard.txt
python -m streamlit run dashboard.py
```

The check compares each scenario's shortage risk, risk after the existing facility, recommended limit and risk after that limit with the student's Exercise 5 comparison. It also checks the deterministic forecast and original path reconciliation.

## Student verification (pending)
1. Select Baseline, credit DKK 250,000 and target 5%. Compare with Excel.
2. Increase selected credit to DKK 310,000 and verify the residual risk is 4.92%.
3. Select Payment delay and verify the recommended limit is DKK 810,000.
4. Select Capex deferral and verify the existing facility meets the 5% target.
5. Change the risk tolerance and explain how the required facility changes.
6. Save original screenshots and a comparison CSV if desired. Explain the dashboard's educational and professional value in your own words.

The scenario slider and tolerance are decisions, not additional stochastic assumptions. The chart always shows the original deterministic baseline as a reference. No new experiments or student verification are claimed until the student runs the dashboard.
