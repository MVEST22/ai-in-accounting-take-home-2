# Step 1 — Learn the technology

## Concept

Monte Carlo simulation estimates the distribution of possible results by repeatedly sampling uncertain inputs and evaluating a model. For liquidity management, the uncertain input can be the week in which a customer pays an invoice. A model can estimate the proportion of scenarios where the cash balance falls below zero, rather than relying exclusively on one forecast.

## Learning sources

Read these sources and record your own observations:
- IBM, [What is Monte Carlo simulation?](https://www.ibm.com/think/topics/monte-carlo-simulation?v=1.0.24) — principle of repeated random sampling.
- Association of Corporate Treasurers, [Practical liquidity management for treasurers](https://learning.treasurers.org/node/729) — why a rolling 13-week cash forecast is useful.
- NumPy, [Random Generator](https://numpy.org/doc/stable/reference/random/generator.html) and [Generator.choice](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.choice.html) — sampling discrete outcomes for the later larger model.
- Python, [random module](https://docs.python.org/3/library/random.html) — standard library used in the introductory script.

## Exercise 1 — One uncertain invoice

All amounts in DKK, all assumptions illustrative. Opening cash is 100,000. An invoice of 150,000 is due this week. Payments of 200,000 are certain. The customer has an 80% probability of paying this week and a 20% probability of paying after this week. No other receipts or payments occur.

Cash at the end of the week equals opening cash plus receipts minus payments.

1. Calculate the closing cash for both possible outcomes by hand.
2. Before running the script, predict the probability of negative closing cash and the average closing cash.
3. Download [intro_simulation.py](intro_simulation.py) and run it with Python (no external packages needed):
   ```
   python intro_simulation.py --trials 100
   python intro_simulation.py --trials 10000
   python intro_simulation.py --trials 10000 --late-probability 0.40
   ```
4. Compare the simulation results to your manual predictions. Explain the effect of increasing sample size and increasing the delay probability. Repeat with a different seed if helpful.

A random seed makes a run reproducible. A larger sample generally reduces sampling error, but cannot eliminate the error caused by incorrect assumptions. Negative week-end cash is a simplified indicator; intraperiod cash timing is not captured.

## Student learning log (to be completed by the student)

- Manual calculations and predicted risk:
- Results for 100 trials:
- Results for 10,000 trials:
- Results for 40% delay probability:
- Interpretation and limitations:
- Sources actually read and time actually spent:
