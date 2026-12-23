# Project status

## Verified
- UCI Online Retail workbook fingerprint and row count.
- Sequential cleaning audit and one row per eligible invoice.
- Python cohort calculations cross-checked with SQLite on the invoice table.
- 1,923 eligible buyers, 1,310 observed repurchases and 613 inactive buyers at day 90.
- Offline dashboard totals and window switching logic checked.

## Next checks
1. Follow docs/RUN.md to reconcile segment totals in Excel.
2. Run sql/setup.sql and sql/segments.sql in MySQL 8 and compare against outputs/segments.csv.
3. Build the Power BI report and test filter totals against the Python results.
4. Repeat the cohort design across additional cutoff dates to check seasonality.

This study describes historical purchases. No campaign has been run.
