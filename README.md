# Which buyers should receive a win-back reminder?

**Test two groups before choosing a permanent audience.** Among 1,923 buyers active in the 90 days before 1 September 2011, 613 (31.88%) made no purchase in the next 90 days.

![Repeat buyers last seen 31–90 days earlier had the most inactive buyers, while single-invoice buyers in that interval had the highest rate.](docs/retention.svg)

[Download project](https://github.com/utkrshkr/customer-retention-analytics/archive/refs/heads/project/retention.zip) · [Run the analysis](docs/RUN.md) · [Monthly cohorts](outputs/cohorts.csv) · [Validation](PROGRESS.md)

## What changes the decision?

- **Volume and value.** Repeat buyers generated 96.10% of observed pre-cutoff gross purchases among eligible buyers. Of the 718 repeat buyers last seen 31–90 days earlier, 217 went inactive. Those 217 had previously spent £237,260 in total, with a £653 median. Capping each eligible buyer’s gross spend at the 99th percentile still puts this group first in September at £224,847. Historical spend cannot tell us how much a reminder would recover.
- **Timing.** Across [seven monthly cutoffs](outputs/sensitivity.csv), single-invoice buyers last seen 31–90 days earlier led on inactive count five times. The September leader topped uncapped prior spend among inactive buyers three times and capped spend twice. These snapshots overlap and have different lengths of purchase history. They cannot isolate Christmas effects.
- **Uncertainty.** Among single-invoice buyers, inactivity differed by 2.63 percentage points between older and more recent purchases (approximate 95% interval −7.17 to +12.44). Among repeat buyers the gap was 10.83 points (+6.45 to +15.20). These unpooled normal intervals assume independent buyers under a repeat-sampling model. The first interval includes zero and meaningful differences in both directions.
- **Window choice.** Of 1,195 buyers inactive at day 30, 582 returned by day 90. A short window can trigger premature outreach.

## Experiment proposal

At the next cutoff, select contactable buyers last seen 31–90 days earlier. Within each invoice group, randomly assign a reminder or no message before observing returns. Compare 90-day repurchase rates within each group. Set a minimum worthwhile lift and size the test before launch. Expand only if incremental contribution after costs supports it. Track unsubscribes. No campaign ran and margins are unavailable.

## Data boundaries

Single means one invoice since records began on 1 December 2010. Customers may have bought earlier. This UK retailer has no reliable wholesale flag. The spend cap tests sensitivity to large accounts without guessing their business type. Transactions reveal purchase patterns but cannot establish customer motives.

Of 541,909 lines, 135,080 lacked buyer IDs, 8,905 further lines were cancellations and 40 more had nonpositive quantity or price. Missing IDs can bias the sample. The 397,884 qualifying lines include 5,192 exact repeats retained because no line ID identifies errors. These can inflate gross spend, which includes charges and excludes refund adjustments. See the [audit](outputs/audit.csv).

Source — D. Chen (2015), [Online Retail](https://doi.org/10.24432/C5BW33), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Outputs are filtered and aggregated derivatives.
