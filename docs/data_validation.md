# Data validation

Independent read-only CSV audit, November 1–30, 2020. Reproduce with python scripts/validate_data.py from the repository root (requires pandas). All 27 checks passed.
This audit validates the CSV files independently. Separately, a local Power BI Desktop smoke test confirmed that the PBIP project opened and refreshed successfully in the author's Windows environment. 
| File | Rows | Columns |
|---|---:|---:|
| raw_ga4_events | 274,498 | 13 |
| Fact_Events | 274,498 | 11 |
| Fact_Sessions | 107,210 | 23 |
| Dim_Customers | 78,738 | 5 |
| Dim_Date | 30 | 11 |
| Dim_Device | 12 | 3 |
| Dim_Geography | 727 | 3 |
| Dim_Traffic | 10 | 3 |

## Executed checks

```text
PASS: Dim_Customers keys nonnull and unique
PASS: Events Customer_Key references valid
PASS: Sessions Customer_Key references valid
PASS: Dim_Date keys nonnull and unique
PASS: Events Date_ID references valid
PASS: Sessions Date_ID references valid
PASS: Dim_Device keys nonnull and unique
PASS: Events Device_ID references valid
PASS: Sessions Device_ID references valid
PASS: Dim_Geography keys nonnull and unique
PASS: Events Geography_ID references valid
PASS: Sessions Geography_ID references valid
PASS: Dim_Traffic keys nonnull and unique
PASS: Events Traffic_ID references valid
PASS: Sessions Traffic_ID references valid
PASS: Event keys unique and nonnull
PASS: Session keys unique and nonnull
PASS: Events have matching session pairs
PASS: Raw and processed event counts agree
PASS: Raw and processed recorded revenue agrees
PASS: Per-session event counts agree
PASS: Nonnegative and nonnull durations
PASS: session_start counts and flags agree
PASS: view_item counts and flags agree
PASS: add_to_cart counts and flags agree
PASS: begin_checkout counts and flags agree
PASS: purchase counts and flags agree
Events=274498; Sessions=107210; Users=78738; Purchase events=2054; Purchasing users=1532; Purchase sessions=1617; Revenue=144260.00; Nonblank purchase revenue=1998
Observed date IDs: 20201101 to 20201130
Passed 27/27 checks
```
