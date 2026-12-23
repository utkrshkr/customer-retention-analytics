# Windows walkthrough

## First 15 minutes

Extract the ZIP completely. Open dashboard.html with Edge or Chrome. Switch the time window and compare counts with rates. This offline snapshot shows the verified run. Rebuild it using the command below if you change data.

Open outputs/segments.csv in Excel. If everything lands in column A use Data > From Text/CSV and choose comma. In H2 enter =C2-D2 and fill down through H5. Compare with F. In I2 enter =H2/C2 and format as Percentage with two decimals. Compare with G, which already contains percentage points. In I6 enter =SUM(H2:H5)/SUM(C2:C5). Explain why averaging group percentages changes the answer. Save practice edits as a separate .xlsx.

## Reproduce with Python

Use Python 3.11 on Windows. In the extracted retention folder click the address bar, type cmd and press Enter. Run each line separately. Packages require internet.

    py -3.11 -m venv .venv
    .venv\Scripts\python -m pip install -r requirements.txt
    .venv\Scripts\python analyze.py
    .venv\Scripts\python dashboard.py

If py is unavailable, check python --version and use python instead of py -3.11 with a 3.11 installation. Close CSVs before rerunning. The script downloads the workbook if absent. For manual download go to https://archive.ics.uci.edu/dataset/352/online+retail and extract Online Retail.xlsx into data. Leave the original untouched.

## What each file does

- README.md explains the decision. PROGRESS.md records verification and what to do next. This guide is docs/RUN.md.
- requirements.txt lists the Python packages. .gitignore keeps the workbook, temporary files and local environment out of Git.
- analyze.py checks the workbook fingerprint, cleans lines, groups invoices, labels buyers, then runs sql/segments.sql in built-in SQLite to independently check the four groups using the invoice table. dashboard.py turns buyer totals into dashboard.html.
- outputs/audit.csv counts cleaning decisions. orders.csv has one row per invoice. buyers.csv has one row per eligible buyer, with 1 for a subsequent purchase and 0 for none in each window. segments.csv has one row per group.
- sql/setup.sql creates a MySQL practice table. sql/segments.sql groups earlier purchases and joins one later record per buyer so multiple purchases cannot inflate counts.

## MySQL 8 and Workbench

Open a local connection. File > Open SQL Script > sql/setup.sql. Use the lightning bolt. Refresh Schemas. In retention_lab right-click retail_orders > Table Data Import Wizard. Pick outputs/orders.csv, select the existing table, confirm the four matching columns and import once. Check with SELECT COUNT(*) FROM retention_lab.retail_orders; expect 18,532. Double-click retention_lab to set the default database. Run sql/segments.sql. Compare each row with segments.csv. If the table already contains data, check it before importing. Do not append a second copy.

## Power BI Desktop

Home > Get data > Text/CSV > outputs/buyers.csv > Transform Data. Name the table Buyers. Set buyer to Text, last_day to Date, gross_gbp to Fixed decimal, segment and recency to Text and remaining fields to Whole number. Close & Apply. Use only this buyer table for the first page. Create each measure separately via Modeling > New measure.

    Eligible = COUNTROWS(Buyers)
    Returned 90 = SUM(Buyers[back90])
    Inactive 90 = [Eligible] - [Returned 90]
    Inactive Share = DIVIDE([Inactive 90], [Eligible])
    Returned 30 = SUM(Buyers[back30])
    Returned 60 = SUM(Buyers[back60])

Format Inactive Share as Percentage with two decimals. Build three cards for Eligible, Inactive 90 and Inactive Share. Create a matrix with segment and recency in Rows and those three measures in Values. Expand both levels. Add a clustered column chart with segment on X, Returned 30, 60 and 90 on Y. Add a recency slicer. Label the report “Repurchase after 1 Sep 2011” and explain the 90-day lookback in a text box.

Clear filters. Expect 1,923 / 613 / 31.88%. Filter to Repeat and 31-90 days. Expect 718 / 217 / 30.22%. Save locally as Retention.pbix. The HTML preview is separate from Power BI.
