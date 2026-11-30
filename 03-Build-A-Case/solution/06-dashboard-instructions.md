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

## Student verification
The student launched the dashboard locally. See the [original screenshot evidence](results/dashboard-evidence/).
- Baseline with DKK 250,000 and target 5%: 10.87% residual risk, DKK 310,000 recommendation.
- Baseline with DKK 310,000: 4.92% residual risk.
- Payment delay: DKK 810,000 recommended.
- Capex deferral: existing facility meets the 5% target.

These four tests reproduce the corresponding Excel results. The separate --check command, CSV export and changing the risk tolerance have not been independently evidenced. The student can additionally test a different tolerance and explain the resulting credit limit.

The scenario slider and tolerance are decisions, not additional stochastic assumptions. The chart always shows the original deterministic baseline as a reference.
