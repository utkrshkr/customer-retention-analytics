# Reproduction record

| Component | Evidence |
|---|---|
| Original Windows run | Python 3.13.7, pandas 2.2.3 and SQLite agreed on 613 inactive buyers. Original browser view confirmed. |
| Revised pipeline | Source workbook checksum, sequential audit, unique invoice check, monotonic repurchase flags and SQLite comparison passed. |
| PostgreSQL 16.2 | All four September segment rows matched pandas. Independently checked buyer denominators and active counts across 78 monthly cohort cells. |
| Sensitivity | Seven overlapping monthly cutoffs from March to September 2011. Spend caps are calculated across eligible buyers at each cutoff. |
| Pending desktop validation | Revised dashboard on Windows, Excel workbook, Power BI report and MySQL 8 import. |

Next, reconcile the Excel summary against the buyer table, then check Power BI slicers. See [reproduction instructions](docs/RUN.md).
