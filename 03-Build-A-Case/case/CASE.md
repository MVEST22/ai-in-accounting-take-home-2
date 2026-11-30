# Can the company meet its financial obligations?
## Monte Carlo simulation for corporate liquidity management

## Background
Nordhavn Supply ApS is a fictional Danish wholesaler with an illustrative annual invoiced volume of DKK 25 million. As its financial controller, you must assess cash adequacy over the next 13 weeks. The bank has granted an undrawn DKK 250,000 credit facility and the company has DKK 500,000 opening cash. Management wants the probability of a cash shortfall even after using available credit to be no greater than 5% over the entire forecast horizon.

The accounting team has supplied historical settled invoices, a schedule of opening and projected customer invoices, and planned cash payments. All records are synthetic. Due and payment weeks are indexed relative to the forecast opening (week 0). Future invoicing amounts and operating payments are assumed known for this exercise; only timing of customer payments is random. No opening invoices are overdue, all modelled invoices eventually pay in full, no early payments are modelled, and there are no credit interest charges, draw fees or cash flows beyond those listed. Evaluate week-end balances, not intraday liquidity. These assumptions deliberately simplify reality and must be challenged.

## Starting materials
Read [DATA_DICTIONARY.md](DATA_DICTIONARY.md). Download the four CSV files in this folder: historical_invoices.csv, forecast_invoices.csv, weekly_payments.csv, assumptions.csv. Use Excel for manual checks and Python (NumPy recommended) for the simulation. No external financial data or paid service is required. AI may help implement code; the student must verify and interpret outputs and retain evidence of their own work.

## Student tasks and required outputs

### 1. Understand and inspect the data
Calculate each historical invoice's delay in weeks (paid_week minus due_week). Report the number of invoices, total amount, on-time share, average delay and distribution of delays (0–4 weeks) for each customer segment. Compare an invoice-count weighted distribution to an amount-weighted distribution and justify which to use when sampling an individual invoice. Check unique IDs, positive amounts, week ranges and segment coverage. Save your calculations and an explanation of the most important differences between segments.

### 2. Build a deterministic forecast
Assume each invoice is received in its due week. Build a 13-row table of receipts, payments, net cash flow and closing cash before financing. Calculate the minimum closing balance and any credit requirement. Explain why closing cash at week 13 alone is insufficient.

### 3. Construct and validate a simulation
Use empirical historical delay values within each customer segment. For each invoice independently sample one delay with replacement; add the delay to its due week. Sum receipts by simulated payment week. Invoices paid after week 13 remain receivable and must not be added to week 13. For each path calculate cash recursively from opening cash plus receipts minus payments. Use a fixed random seed, 10,000 paths and store at least the minimum cash and weekly balances. AI may assist in writing code, but you must explain and test it.

Before running the full model, use a hand-check: opening cash 100,000, one invoice for 100,000 due week 1 but paid week 2, and payments of 80,000 in each of weeks 1 and 2. Calculate both balances, the required credit and the unpaid receivable after week 1; compare your calculation to your code. Also check a zero-delay simulation matches the deterministic forecast and that total invoice value equals receipts through week 13 plus later receivables for every path.

### 4. Analyse liquidity risk
Report the median and 5th/95th percentile of weekly cash, the probability of any negative cash balance, and the probability of a minimum balance below minus the existing facility. Required credit for each path = max(0, minus the minimum balance, including week 0). Determine the smallest available limit in DKK 10,000 increments that leaves at most 5% of paths with required credit above it. Report how much additional credit beyond the existing facility this implies (never less than zero). Use an empirical exceedance check, not just a rounded percentile. Compare results using 1,000 and 10,000 simulations and a second seed. Show the effect of the number of paths and sampling variability.

### 5. Stress test and advise management
Compare the baseline with the three scenarios below. Each scenario is a separate change to the baseline, not a cumulative change.

| Scenario | Exact model change |
| --- | --- |
| Baseline | Sample historical payment delays by segment. No change to payments. |
| Customer payment delays | Add one week to the sampled payment week of every forecast invoice, including opening receivables. |
| Unexpected expense | Add a one-off DKK 250,000 cash outflow in week 8. |
| Capital expenditure deferral | Move the DKK 165,000 planned investment from week 6 to week 14. Do not treat it as a permanent cost saving. |

Use the same underlying random delay draws in each scenario so the comparison isolates the scenario change. Record the assumptions, compare shortage probabilities before and after the current facility, peak funding requirements (median, 95th percentile and maximum simulated), the smallest credit limit satisfying the 5% risk criterion, and additional financing needed. Explain why these changes matter; discuss the potential costs of deferring investment and the obligation outside the forecast horizon. Recommend a financing action and explain the trade-offs, including ignored interest and uncertainty in synthetic historical data. Discuss independence, concentration, default, seasonal changes and weekly aggregation as limitations.

### 6. Communicate and evaluate
Create a chart of the weekly cash percentile bands, deterministic forecast and credit threshold, and a small interactive dashboard or equivalent reproducible scenario interface. Save the code, actual experiment outputs and charts separately from starter data. Explain the meaning of each risk measure in plain English, compare the technology with a conventional spreadsheet forecast, and document what you personally tested, learned and changed. Invite a classmate to try the case if feasible; record genuine feedback and changes only if obtained.

## Submission checklist
- Data-analysis and deterministic forecast calculations.
- Working simulation and validation evidence, reproducible settings and actual result files.
- Stress-test comparison, dashboard or scenario interface, and management recommendation.
- Learning sources and a reflection on educational and professional value; distinguish what you did yourself from AI assistance.
