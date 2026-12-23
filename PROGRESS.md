# Project status

## Verified
- Reproduced on Windows with Python 3.13.7 and pandas 2.2.3. SQLite and pandas matched. The run flagged a NumPy date warning, so the follow-up boundaries now use Python calendar dates.
- UCI Online Retail workbook fingerprint and row count.
- Sequential cleaning audit and one row per eligible invoice.
- Python cohort calculations cross-checked with SQLite on the invoice table.
- 1,923 eligible buyers, 1,310 observed repurchases and 613 inactive buyers at day 90.
- Offline dashboard totals and window switching logic checked.
- Windows browser screenshots confirm the 90-day view matches all four segments and the overall 613 of 1,923 inactive buyers (31.88%).

## Next checks

1. Follow docs/RUN.md to reconcile segment totals in Excel.
2. Run sql/setup.sql and sql/segments.sql in MySQL 8 and compare against outputs/segments.csv.
3. Build the Power BI report and test filter totals against the Python results.
4. Repeat the cohort design across additional cutoff dates to check seasonality.

This study describes historical purchases. No campaign has been run.
