# Exercise 1 — Historical payment behaviour

## Student hypothesis
Before analysing the data, the student expected established customers to have the highest average payment delay, reasoning that new customers might want to establish a good partnership while existing customers might perceive more flexibility.

## Student's Excel results
The student imported the historical CSV, calculated payment delays as paid_week minus due_week and created three PivotTables. The results below are transcribed from the student's screenshots and cross-checked against the original CSV.

| Segment | Invoices | Total DKK | Average delay (weeks) | On time by count |
|---|---:|---:|---:|---:|
| Established | 78 | 9,736,000 | 0.448718 | 67.95% |
| New | 52 | 5,745,000 | 1.423077 | 15.38% |
| Retail | 78 | 9,519,000 | 0.743590 | 56.41% |
| Total | 208 | 25,000,000 | 0.802885 | 50.48% |

### Invoice-count distribution (percent)
| Segment | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Established | 67.95 | 23.08 | 5.13 | 3.85 | 0.00 |
| New | 15.38 | 48.08 | 19.23 | 13.46 | 3.85 |
| Retail | 56.41 | 21.79 | 15.38 | 3.85 | 2.56 |
| Total | 50.48 | 28.85 | 12.50 | 6.25 | 1.92 |

### Amount-weighted distribution (percent)
| Segment | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| Established | 67.91 | 23.64 | 4.60 | 3.84 | 0.00 |
| New | 15.39 | 45.97 | 20.61 | 14.15 | 3.88 |
| Retail | 53.36 | 23.44 | 14.97 | 4.73 | 3.51 |
| Total | 50.30 | 28.70 | 12.23 | 6.55 | 2.23 |

Percentages rounded independently. The simulation will sample raw historical observations rather than rounded percentages.

## Interpretation and methodological decision
The fictional data contradict the student's original hypothesis: new customers have the largest mean delay and established customers the smallest. Retail invoices paid late tend to be larger on average, as the amount-weighted on-time share is 3.05 percentage points below the count-weighted share.

The student initially preferred amount weighting because larger invoices matter more financially. Following discussion, the baseline will sample individual historical invoice delays with equal probability within each segment and apply each simulated delay to the actual forecast invoice amount. Amount weighting describes the share of money, not the probability of a randomly selected invoice being late. Modelling delay conditional on invoice size could be a useful extension. Synthetic results are not evidence of real-world segment behaviour.

## Data-quality checks (assistant verification of original GitHub CSV)
- 208 records and 208 unique invoice IDs.
- No missing fields and no non-positive amounts.
- Due weeks -55 to -4; paid weeks -55 to -1.
- Payment delays 0–4 weeks; all three segments represented.
- Total amount DKK 25,000,000.

The original Excel workbook and screenshots have not yet been uploaded. This document records observed results and identifies assistant-assisted validation separately.
