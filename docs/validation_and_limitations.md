# Validation plan and known limitations

Static source review and independent CSV tests are complete as documented in [data_validation.md](data_validation.md). The table identifies residual limitations and tests requiring the Power BI engine.

| Issue / test | Source-based observation | Validation or remediation |
|---|---|---|
| Source portability | Seven CSV references use DataFolder; local refresh succeeded | Verify path configuration and refresh on a clean second machine |
| Source provenance | The dashboard identifies the Google Analytics 4 Obfuscated Sample Ecommerce Dataset hosted on Google BigQuery Public Datasets as its original source. The supplied raw CSV and ETL notebook are available, but their exact extraction query and direct lineage have not been independently verified. | Document the official source and attribution; verify the supplied CSV against the original dataset. Confirm redistribution permissions, currency conventions, sessionization and flag thresholds. Observed analysis period: November 2020. |
| Key integrity | CSV key and referential checks passed | Verify imported model row counts after refresh |
| RFM date filter | Date slicer on segmentation page; static customer fields and single direction relationships | Test slicer; label snapshot or redesign dynamic RFM |
| RFM reference | 2020-12-01 is one day after observed month | Treat as November snapshot; test calculated columns in Desktop |
| RFM priority | Repeat and High Value precede Recent/Reactivation | Confirm overlapping rules with test customers; check percentile ties |
| Day axis | Date_FA = DAY(Date); cohort table uses Sum(Date_FA) | Test multi-month range; replace with unique date or proper Persian calendar |
| Funnel | Independent stages and co-occurrence, not chronological order | Compare with event timestamp-based sequential funnel; document intended semantics |
| Revenue | Total Revenue sums all event revenue; attributed revenue filters purchase and uses composite keys | Reconcile event and session totals; test non-purchase revenue, duplicate session IDs and cross-date events |
| Revenue completeness | Coverage checks nonblank, not positive amounts or money completeness | Audit blanks, zeros, refunds and currency conventions |
| User/session denominator | DISTINCTCOUNT can include blank; event and session populations differ | Check null customers and repeated Session_ID across customers |
| Duration | Only flag 0 in average/median; notebook defines duration flags; upstream session construction remains unverified | Verify units, negatives, extreme values and group consistency |
| Retention | First session is filter-context dependent; overall observed horizon used for eligibility | Test first-day attribution and cross-device/channel returns; verify day 7/14 boundary and zero eligible cases |
| Share baseline | ALLSELECTED depends on current report selection | Test totals, slicers and country/city drill-through; compare pp vs percent |
| Geo opportunity | Country-only scenario, not forecast | Confirm blanks at totals/city and avoid aggregation as actual purchases |
| Local date tables | Four auto date tables plus template | Check dependencies before disabling auto date/time |
| UI | PBIP opens and refreshes locally; report definitions were statically reviewed | Verify all page rendering, navigation, bookmarks, filter propagation, drill-through, readability and performance |
| Release | Local cache/settings excluded | Confirm dataset publishing rights and privacy before sharing; raw and processed data retained in private package |
