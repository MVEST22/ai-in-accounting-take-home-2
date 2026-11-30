# Part 3 — Build a Case

## Topic
Monte Carlo simulation for short-term corporate liquidity management.

Nordhavn Supply ApS is a fictional Danish wholesaler assessing 13-week liquidity risk under uncertain customer payment timing. All financial data are synthetic.

## Learning and case design
- [Learning exercise and sources](01-Learn-the-Technology/README.md)
- [Student learning reflection](01-Learn-the-Technology/learning_reflection.md)
- [Teaching case and starter data](case/CASE.md)
- [Case design decisions](case/DESIGN_DECISIONS.md)

## Worked solution and student evidence
1. [Historical analysis](solution/01-historical-analysis.md) and [deterministic forecast](solution/02-deterministic-forecast.md): [original Excel workbook](solution/Exercise%201%2C2.xlsx).
2. [Simulation and validation](solution/03-simulation-instructions.md): [Python script](solution/liquidity_simulation.py) and [original baseline results](solution/results/baseline_n10000_seed42/).
3. [Liquidity risk analysis and recommendation](solution/04-liquidity-risk-recommendation.md): [original Excel workbook](solution/Exercise%204.xlsx) and [additional simulation runs](solution/results/).
4. [Stress testing instructions](solution/05-stress-test-instructions.md) and [student conclusions](solution/05-stress-test-conclusions.md): [Python script](solution/stress_test.py), [original Excel workbook](solution/Exercise%205.xlsx) and [original stress-test outputs](solution/results/stress_n10000_seed42/).
5. [Interactive dashboard instructions](solution/06-dashboard-instructions.md): [Python dashboard](solution/dashboard.py) and [local execution screenshots](solution/results/dashboard-evidence/).

## Final reflection and supporting documentation
- [Student-approved final reflection](FINAL_REFLECTION.md)
- [Supporting documentation and evidence guide](SUPPORTING_DOCUMENTATION.md)

## Status
The teaching case, original calculations, simulation runs, stress tests, locally demonstrated dashboard and final reflection are included. The dashboard screenshots demonstrate scenario selection and the credit facility control at a 5% tolerance; other interface tests are not claimed. No peer testing is claimed.
