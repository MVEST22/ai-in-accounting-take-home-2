# Exercise 1 — Historical payment behaviour

## Primary evidence
The student's original Excel workbook, `Exercise 1,2.xlsx`, is the primary solution for Exercises 1 and 2. The student supplied the workbook, and inspection confirmed the historical invoice sheet contains 208 payment-delay formulas and that the workbook includes three PivotTables.

**Workbook upload to this directory is pending.** Once uploaded, open [the original workbook](Exercise%201%2C2.xlsx).

Relevant worksheets: `historical_invoices`, `Pivot 1`, `Pivot 2` and `Pivot 3`. These contain the student's original calculations, payment-delay distributions and charts. The assistant's previous numerical summaries have been removed from the current version of this document in favour of the student's own work.

## Student's hypothesis and methodological discussion
The student initially expected established customers to have the highest average delay, reasoning that new customers might want to establish a good partnership while existing customers might expect more flexibility. The fictional dataset did not support that hypothesis.

The student initially preferred amount weighting because larger invoices matter more financially. Following discussion, the baseline will sample individual historical invoice delays with equal probability within each segment and apply each simulated delay to the actual forecast invoice amount. Amount-weighted distributions remain useful as supplementary analysis. These are synthetic data, not evidence of real-world segment behaviour.

## Supplementary input validation
The assistant independently verified the original starter CSV for unique IDs, missing fields, positive amounts, valid payment weeks and segment coverage. No issues were found. This is supplementary verification, not the student's calculation evidence.
