# Reproduce the analysis

## View the report

Extract the repository ZIP and open dashboard.html in a browser. The report works offline. At 90 days expect 1,923 eligible buyers, 613 inactive buyers and a 31.88% inactivity rate.

## Python on Windows

From the repository root in Command Prompt, use an activated environment with pandas and openpyxl. For a fresh installation run these once.

```cmd
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Run in order. Close output CSVs in Excel first.

```cmd
python analyze.py
python sensitivity.py
python dashboard.py
python chart.py
```

| Script | Input and output |
|---|---|
| study.py | Defines the reference date, fixed horizons and bounds. The checked-in report describes the September run. |
| analyze.py | Downloads and checks the original UCI Excel workbook, writes the audit, groups lines into orders and buyers, then verifies segments with SQLite. Writes settings.csv for SQL. |
| sensitivity.py | Reads orders.csv. Repeats the analysis on monthly cutoffs with full follow-up, calculates uncertainty for the final date and exports sensitivity.csv. |
| dashboard.py | Turns buyers.csv into dashboard.html. Each back flag equals one when a qualifying invoice occurs in that window. |
| chart.py | Turns the latest sensitivity rows into the README graphic. |

At the reference date, history includes all observed orders before September. Eligibility requires a purchase between 3 June and 31 August inclusive. Follow-up spans 1 September through 29 November. Start dates are inclusive and stop dates exclusive. Features use only history. The spend sensitivity caps each buyer at the cohort’s 99th percentile before summing over those who later became inactive.

## Excel

Open outputs/segments.csv and save a separate .xlsx copy. Add retention, spend per buyer and share of all inactive buyers in H:J. Check that the shares total 100%. For overall retention divide total returning buyers by total buyers. Column G already contains percentage points.

For an independent check use Data → Get Data → Blank Query → Advanced Editor. Paste [Retention.pq](../bi/Retention.pq), set BuyerFile to the absolute path of outputs/buyers.csv and name the query Buyers. Add a second blank query using [ExcelSegments.pq](../bi/ExcelSegments.pq). Load the summary to a new sheet. Format retention and inactive_contribution as percentages. Compare the four groups to your manual results.

## PostgreSQL and SQLite

The Python pipeline runs [segments.sql](../sql/segments.sql) in SQLite. To verify independently on Linux with PostgreSQL 16 binaries on PATH, run as an ordinary user from the repository root.

```sh
python sql/validate.py
```

The validator uses initdb and postgres in single-user mode in a disposable directory. It imports orders and settings, compares segments with pandas, and runs [cohorts.sql](../sql/cohorts.sql). Each monthly cohort starts with the first observed purchase month. Month zero is 100% by construction. Later cells measure purchase activity in that particular calendar month, even after skipped months. Future cells are omitted. The partially observed last month is excluded. The 78-cell check is specific to this pinned dataset.

## MySQL 8 alternative

Run sql/setup.sql in Workbench. Import outputs/orders.csv into retail_orders and outputs/settings.csv into study_settings with Table Data Import Wizard. Check for exactly 18,532 invoices and one settings row before running sql/segments.sql in retention_lab. On repeat runs avoid duplicate imports. The monthly grid query uses PostgreSQL syntax.

## Power BI Desktop

Create the Buyers query from Retention.pq as above in Transform data. Close & Apply. Use Modeling → New measure for each expression in [Measures.dax](../bi/Measures.dax). Format shares as percentages and gross and median as GBP.

1. Add cards for Eligible, Inactive 90 and Inactive Share.
2. Add a matrix with segment then recency in rows. Show Inactive 90, Inactive Share, Inactive Prior Gross and Median Spend. Median Spend covers all buyers in the row.
3. Add a recency slicer. Repeat buyers last seen 31–90 days ago should give 718 eligible, 217 inactive, 30.22% inactive and £237,259.93 in prior purchases by inactive buyers.
4. On a separate page import outputs/cohorts.csv without joining it to Buyers. Use cohort as date rows without hierarchy, month_index as columns, and maximum active_pct as values with background colour formatting. Disable totals and leave unavailable cells blank. Values already range from 0 to 100.
5. Save locally as Retention.pbix. The repository contains the query and measure definitions only.
