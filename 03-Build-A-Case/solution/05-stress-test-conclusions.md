# Exercise 5 — Student hypothesis and conclusions

The original calculation and chart evidence is [Exercise 5.xlsx](Exercise%205.xlsx). The [original local simulation outputs](results/stress_n10000_seed42/) contain three sets of 10,000 paired stress paths, run settings and validation.

## Initial hypothesis (student's answer, minor grammar corrections)

I expect the unexpected expense to have the highest negative impact, since it is something additional the company has to pay, which negatively impacts its cash flow. In the first scenario, the company will still receive all of its payments; they are just delayed by one week. In the last scenario, I expect a positive impact on liquidity since it is an expenditure that has been postponed.

## Student's interpretation (minor grammar corrections)

### 1. Impact of delayed customer payments

Delayed customer payments have a larger negative impact because the total amount is higher than the one unexpected payment. It is not just one customer but all of them that have delayed their payments. Therefore, the total liquidity missing from this is much higher, and the remaining balance might not be enough for the company to cover its own financial responsibilities.

### 2. Recommended credit facility

I would still recommend the credit facility of DKK 310,000 because I expect the probability of all payments being delayed by an additional week to be very low. Also, the impact of the unexpected expense was not as high as I initially expected.

### 3. Postponement of capital expenditure

If the company has the liquidity to finance the payment now, I would not recommend postponing it, unless they want to have a higher safety margin for unexpected payments or further delayed customer payments. The expenditure will still have to be paid in week 14.

## Student's reflection on limitations (minor grammar corrections)

I think the reliability of the model would be much lower if the company had one large customer, since this customer's payments affect the company's liquidity so much. If they end up delaying their payments, that might be enough for the company to run out of liquidity.

I think it is quite similar if several customers were to experience financial difficulties, because their combined payment delays could have a much larger impact than what has been accounted for on average in the simulation.

## Additional points discussed with AI

The stress scenarios are conditional tests, not estimates of their occurrence probabilities. The baseline limit is not sufficient to meet the 5% criterion under the delay or unexpected-expense stress individually. The student considers the universal delay scenario unlikely, but its probability has not been estimated. Contingency financing and monitoring are relevant. Capex deferral is temporary and may create operational or investment costs; the obligation remains outside the forecast horizon. Interest and borrowing fees are omitted. The model assumes full eventual payment, independent draws, representative historical payment timing and weekly closing balances; it does not explicitly model customer defaults, seasonal variation, intraweek shortages, correlated delays or concentration. The synthetic data supports learning, not an actual company's risk estimate.
