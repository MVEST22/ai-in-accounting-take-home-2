# Starting materials

All figures are nominal DKK. Invoice values are positive integers; payment components may be zero. CSV files are UTF-8 and comma-delimited. No real company or customer data is used.

| File | Field | Meaning |
|---|---|---|
| historical_invoices.csv | invoice_id | Unique settled invoice identifier |
| | customer_segment | Established, Retail or New (fictional segments) |
| | amount_dkk | Full invoice value |
| | due_week | Contractual due week relative to forecast opening, -55 through -4 |
| | paid_week | Observed settlement week; all payments at or before week 0 |
| forecast_invoices.csv | invoice_id | Unique future receipt identifier |
| | customer_segment | Segment matching the historical data |
| | amount_dkk | Assumed receipt in full |
| | due_week | Contractual or projected receipt week 1–13 before delay |
| | source | Opening receivable or projected invoice; amounts fixed in the simulation |
| weekly_payments.csv | week | Forecast week 1–13 |
| | supplier_dkk, payroll_dkk, overhead_dkk, tax_dkk, capex_dkk | Known cash disbursements; sum these to obtain weekly payments |
| assumptions.csv | parameter, value, unit | Model parameters, including risk tolerance as a fraction |

Historical data cover 52 due weeks, with four additional weeks for all receipts to settle before opening. The paid sample was synthetically generated with segment-specific delays (0–4 weeks), not observed in a real company. The future forecast includes invoices not yet due at opening and projected invoices; it assumes no other opening receivables. The historical sample is illustrative and not a full accounting ledger. The actual historical annual total is set to DKK 25m solely to give the case scale.

The base payment schedule includes DKK 165,000 of capex in week 6 and no other capex. Scenario adjustments must be applied to a copy of the baseline inputs; never overwrite the starting CSVs.
