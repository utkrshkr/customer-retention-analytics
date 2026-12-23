# Who should receive a win-back offer?

A UK retailer can test one customer group first. Which group has enough inactive buyers to justify an experiment? This historical analysis uses real transactions. No campaign or financial gain is claimed.

**Download the repository ZIP, extract it and open dashboard.html in a browser** for the interactive summary. Then open outputs/segments.csv in Excel. See docs/RUN.md to reproduce the analysis or build the Power BI report.

## Decision memo

Of 1,923 buyers active during the 90 days before 1 September 2011, 1,310 bought again over the next 90 days. The other 613 (31.88%) had no qualifying purchase. Rates depend on the observation window. Only 728 returned by day 30 and 1,077 by day 60. A 30-day rule would flag 582 buyers who returned by day 90.

| Prior invoices | Last purchase | Buyers | Inactive | Inactive share |
|---|---|---:|---:|---:|
| One | 31–90 days ago | 293 | 167 | 57.00% |
| One | 1–30 days ago | 149 | 81 | 54.36% |
| Multiple | 31–90 days ago | 718 | 217 | 30.22% |
| Multiple | 1–30 days ago | 763 | 148 | 19.40% |

**First test** — For a new comparable cohort, start with repeat buyers last seen 31–90 days ago if the goal is to reach the largest historical pool of non-returners. The 217 are known only afterwards. Randomize across all eligible members of that segment before observing returns. A blanket coupon risks subsidizing many organic purchases. Start with a low-cost reminder versus no contact, randomize by buyer, and measure the difference in 90-day repurchase rates. Check sample size against a minimum worthwhile lift before launch. Track unsubscribes and incremental contribution after contact costs. Margins and outreach data must come from the business.

**Alternative** — If prioritizing the highest observed inactivity rate, test second-order onboarding among single-invoice buyers. The small gap between the two single-invoice groups does not establish an optimal contact day. Newer buyers have had less time to accumulate invoices. Compare similar acquisition months and repeat across seasons before rollout.

## Definitions and limits

- An order is a known-customer invoice with at least one positive-price, positive-quantity line excluding C-prefixed cancellations. Gross GBP includes charges and does not deduct refunds. It is neither profit nor recoverable revenue.
- History starts 1 December 2010. Single means one observed invoice before September, possibly one of many lifetime purchases. Activity requires a qualifying purchase from 3 June through 31 August 2011. Follow-up covers 1 September through 29 November inclusive. Later data are deliberately unused.
- 135,080 lines lack a customer ID. Exclusion may bias the cohort. 5,192 repeated eligible lines are kept because no line identifier exists. They may inflate gross sales but cannot add invoices. See outputs/audit.csv. Its last row is a subset, not an additional exclusion.
- Inactivity is temporary by definition. Seasonality, gift purchases, wholesale customers and purchase cycles may explain patterns. Transactions cannot reveal motives. Collect survey, delivery, service and product-availability data to investigate.
- Source: Chen, D. (2015). [Online Retail](https://doi.org/10.24432/C5BW33). UCI Machine Learning Repository. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original workbook unchanged. CSVs and browser summary are filtered and aggregated derivatives. No synthetic records.
