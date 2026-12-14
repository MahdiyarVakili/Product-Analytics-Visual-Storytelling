# Semantic model and data preparation

## Architecture
Two imported facts and five shared dimensions form a fact constellation. `Funnel_Stages` is a disconnected calculated selector. Four local date tables and one date template are system-generated. No direct physical relationship joins the facts.

```mermaid
flowchart TD
  C[Dim_Customers] --> E[Fact_Events]
  C --> S[Fact_Sessions]
  D[Dim_Date] --> E
  D --> S
  V[Dim_Device] --> E
  V --> S
  G[Dim_Geography] --> E
  G --> S
  T[Dim_Traffic] --> E
  T --> S
  F[Funnel_Stages - disconnected]
```

| Table | Intended grain | Source columns |
|---|---|---:|
| Fact_Events | One event row | 11 |
| Fact_Sessions | One session summary row | 23 |
| Dim_Customers | One customer key | 5 |
| Dim_Date | One date | 11 |
| Dim_Device | One device key | 3 |
| Dim_Geography | One geography key | 3 |
| Dim_Traffic | One traffic key | 3 |
| Funnel_Stages | One stage | 2 calculated-table fields |

## Relationships
Each of the following dimension keys is related to the matching field in **both** facts: Customer_Key, Date_ID, Device_ID, Geography_ID, Traffic_ID. The ten relationships use default many-to-one, active, single-direction dimension-to-fact filtering (no overrides in TMDL). Four additional date-part relationships connect customer First_Seen/Last_Seen, Dim_Date.Date and Fact_Events.Event_Time to local date tables.

## Import pipeline
Seven import-mode M partitions load CSVs using File.Contents with the shared text parameter `DataFolder`, comma delimiter, encoding 65001 and QuoteStyle.None. All promote headers and assign types. Fact_Events converts Event_Time and Purchase_Revenue using en-US locale and quantity to Int64. Fact_Sessions keeps First_Event_Time and Last_Event_Time as text. Dim_Date imports Date as date (model dateTime). The supplied ETL notebook prepares the seven model input tables outside Power BI using the existing raw event and session identifiers. Upstream GA4 collection and extraction logic are not supplied.

The seven CSVs are included under `data/processed/`. `DataFolder` is implemented in `expressions.tmdl` and referenced by all seven partitions. Configure it to the extracted folder before opening or refreshing the project (see the root README). The local cache and local settings are excluded; the model must be populated from the CSVs. A local Power BI Desktop smoke test confirmed that the PBIP project opens and refreshes successfully after DataFolder configuration. 

## Attribution semantics
`Total Revenue` sums event revenue without explicitly filtering purchase events. `Revenue per Session` divides this by distinct event Session_ID. `Acquisition Recorded Revenue` captures visible session pairs (Customer_Key, Session_ID), removes filters from the five shared dimensions and applies those pairs to events using TREATAS, with Event_Name = purchase. It attributes matched purchase revenue to the selected session population, including events outside the original event-date context. Device and geography analyses reuse this measure. These two revenue approaches are not interchangeable. Verify identifier uniqueness, missing matches and session-date versus event-date conventions.

## RFM and date handling
RFM fields are refresh-time calculated columns, not date-responsive measures. Recency reference is 2020-12-01, one day after the supplied November 2020 observation window. Date filters on Dim_Date do not flow backwards through facts to customers. `Date_FA` is DAY(Date), not a Persian calendar conversion or unique date. `Cohort_Date_Label` is yyyy-MM-dd. Multiple months can collapse in day-number visuals.
