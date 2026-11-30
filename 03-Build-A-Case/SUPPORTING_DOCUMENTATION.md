# Supporting documentation — Monte Carlo liquidity management

## Purpose and learning sources
This teaching case uses synthetic data for Nordhavn Supply ApS to examine the difference between a conventional 13-week cash forecast and a distribution of potential cash balances under uncertain payment timing. Students explore the financing decision through independent spreadsheet calculations, reproducible simulation experiments and an interactive dashboard.

The [learning exercise](01-Learn-the-Technology/README.md) links to IBM's introduction to Monte Carlo simulation, the Association of Corporate Treasurers' practical liquidity management resource, NumPy's random sampling documentation, and Python's random module documentation. The [introductory experiments](01-Learn-the-Technology/experiment_results.md) and [learning reflection](01-Learn-the-Technology/learning_reflection.md) document the initial learning.

## Evidence and reproducibility
| Component | Evidence |
| --- | --- |
| Case, instructions and starting data | [CASE.md](case/CASE.md), [data dictionary](case/DATA_DICTIONARY.md), [design decisions](case/DESIGN_DECISIONS.md) |
| Exercises 1–2 | [Original Excel workbook](solution/Exercise%201%2C2.xlsx), [historical analysis](solution/01-historical-analysis.md), [deterministic forecast](solution/02-deterministic-forecast.md) |
| Exercise 3 | [Simulation instructions](solution/03-simulation-instructions.md), [Python script](solution/liquidity_simulation.py), [original baseline outputs and validation](solution/results/baseline_n10000_seed42/) |
| Exercise 4 | [Original Excel workbook](solution/Exercise%204.xlsx), [1,000-path run](solution/results/baseline_n1000_seed42/), [alternative seed run](solution/results/baseline_n10000_seed123/), [student recommendation](solution/04-liquidity-risk-recommendation.md) |
| Exercise 5 | [Original Excel workbook](solution/Exercise%205.xlsx), [stress test script](solution/stress_test.py), [original outputs and validation](solution/results/stress_n10000_seed42/), [student conclusions](solution/05-stress-test-conclusions.md) |
| Exercise 6 | [Dashboard source](solution/dashboard.py), [dependencies](solution/requirements-dashboard.txt), [instructions](solution/06-dashboard-instructions.md), [original local screenshots](solution/results/dashboard-evidence/) |

## Educational and professional value
The case connects the timing of accounting cash flows to working capital, liquidity risk, empirical sampling, model validation and financing decisions. Comparing deterministic forecasts with simulated paths demonstrates why a positive expected or final balance does not guarantee sufficient liquidity throughout the horizon. Stress tests illustrate the distinction between permanent cash outflows and timing changes, including the deferred capital expenditure that remains payable in week 14. The dashboard helps users explore financing and risk trade-offs visually.

The student's own baseline recommendation is DKK 310,000 at the stated 5% tolerance. The separate stress tests show that this does not meet the same criterion under the delayed-payment or unexpected-expense scenarios. Their occurrence probabilities were not estimated. The synthetic data, independent payment-delay assumption, omission of defaults and financing costs, weekly aggregation and other limitations restrict real-world interpretation.

## Student contribution and AI assistance
The student's original spreadsheets, locally generated simulation files and screenshots are retained separately from the starter data and AI-assisted code. AI assisted with programming, repository administration, guidance and learning questions. See the [student-approved final reflection](FINAL_REFLECTION.md) for the student's own account of the learning and contribution.

## Verification scope
The supplied simulation validation reports record reconciliation and benchmark checks. Four local dashboard screenshots demonstrate the baseline, increased credit facility, payment-delay scenario and capex-deferral scenario, all at a 5% tolerance, matching the corresponding spreadsheet results. The separate dashboard check command, export control and changes to the risk tolerance are not independently evidenced. No peer feedback is documented.
