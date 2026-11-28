---
name: monthly-metrics
description: Calculate and verify monthly review metrics from the supplied review CSV.
---
Run python metrics.py YYYY-MM monthly.csv, adding the preceding month's CSV as the last argument when available. Check the month and rating range, reconcile retained and duplicate rows to input count, and use first occurrences of exact duplicate rows. Report the retained count, mean stars, count and percentage rated one or two. Use absolute count changes, star differences and percentage-point changes. Mark unavailable comparisons explicitly and round only for display.
