# Product Analytics & Visual Storytelling

Persian-language Power BI case study for e-commerce user behavior, conversion, recorded revenue, engagement, retention, RFM segmentation, device, geography and acquisition. The report contains 10 pages, 83 DAX measures and a fact constellation of two facts and five shared dimensions.

## Dashboard Preview

The Power BI report provides an interactive overview of e-commerce performance, customer behavior, acquisition channels, revenue, segmentation, and retention.

### 1. Executive Overview

High-level business performance, revenue trends, sessions, users, and conversion metrics.

<p align="center">
  <img src="assets/screenshots/01_executive_overview.png" width="900" alt="Executive Overview">
</p>

### 2. Customer Purchase Journey

Conversion funnel analysis, checkout behavior, and customer drop-off across purchase stages.

<p align="center">
  <img src="assets/screenshots/02_purchase_journey.png" width="900" alt="Customer Purchase Journey">
</p>

### 3. Customer Segmentation (RFM)

Customer segmentation based on recency, frequency, and monetary value.

<p align="center">
  <img src="assets/screenshots/05_customer_segmentation_rfm.png" width="900" alt="Customer RFM Segmentation">
</p>

### 4. Customer Retention

Cohort-based retention analysis and returning customer behavior.

<p align="center">
  <img src="assets/screenshots/09_retention_cohorts.png" width="900" alt="Customer Retention Analysis">
</p>

## Observed baseline

November 1–30, 2020; independent CSV calculations, no filters. Currency is unverified.

| KPI | Value |
|---|---:|
| Events | 274,498 |
| Sessions | 107,210 |
| Users | 78,738 |
| Purchase sessions | 1,617 |
| Session conversion | 1.51% |
| Recorded revenue | 144,260 |
| Purchase revenue coverage | 97.27% |

The data contain checkout paths without cart events and many single-event sessions. See [business findings](docs/business_insights.md) for evidence and interpretation. All 27 independent CSV integrity checks passed. The PBIP project was successfully opened and refreshed in Power BI Desktop on the author's Windows environment. 

## Repository layout

- `powerbi/` — PBIP, PBIR and TMDL source definitions
- `data/raw/` — supplied event data
- `data/processed/` — seven model input CSVs
- `docs/` — technical documentation and Persian Word case study
- `scripts/` — path configuration and reproducible read-only validation
- `notebooks/` — executable raw-to-model ETL and baseline comparison
- `requirements.txt` — tested Python dependencies
- `assets/screenshots/` — Power BI dashboard screenshots and visual previews

## Open and refresh on Windows

1. Extract the entire archive to a local folder. Close Power BI Desktop before configuring the source path.
2. From PowerShell in the repository root, run `powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\configure_data_path.ps1` (review the included script first). It updates only the DataFolder expression to the actual extracted `data\processed` folder. Alternatively edit the text value in `powerbi/ProductAnalytics.SemanticModel/definition/expressions.tmdl` to that absolute folder path before opening. The bundled default is `C:\PowerBI_Product_Analytics\data\processed`.
3. Open `powerbi/ProductAnalytics.pbip` using a Power BI Desktop version supporting PBIP/PBIR/TMDL. Enable required preview features if your version requires them. Refresh, approve local source access if prompted, then save.
4. Compare the unfiltered figures to [data validation](docs/data_validation.md). When moving the repository, re-run step 2 or change the DataFolder parameter in Power Query. The seven source queries share this parameter; no original machine path remains.

The local cache and local settings are intentionally excluded. Refresh is required to populate data. The PBIP project was successfully opened and refreshed in Power BI Desktop in the author's local environment. Other users may need to configure their local data paths before refreshing.

## Validate the data independently

Install Python 3 and pandas, then run `python scripts/validate_data.py` from the root. This checks keys, relationships, revenue reconciliation, per-session counts and stage flags. The validation script is read-only. The supplied [ETL notebook](notebooks/Ecommerce_Product_BI.ipynb) reconstructs all seven model input tables from the supplied raw CSV.

## Rebuild model inputs (optional)

With Python 3.13, run `python -m pip install -r requirements.txt`, then `jupyter lab` from the repository root. Open `notebooks/Ecommerce_Product_BI.ipynb` and run all cells in order. Outputs go to `data/processed_rebuilt/` by default; the baseline `data/processed/` is protected. The final cell compares exact CSV field values against the baseline. Keep the original inputs unless an intentional model update is required.

## Documentation

See the [documentation index](docs/README.md), [model architecture](docs/data_model.md), [KPI definitions](docs/kpi_definitions.md), [report design](docs/report_design.md), and [limitations](docs/validation_and_limitations.md).

## Data Source, Rights and Privacy

The project uses the Google Analytics 4 Obfuscated Sample Ecommerce Dataset, hosted through the Google BigQuery Public Datasets program.

**Original Dataset:** `ga4_obfuscated_sample_ecommerce`
**Provider:** Google
**Website:** Google Merchandise Store
**Analysis Period:** November 2020
**Official Source:** Google Analytics 4 BigQuery Sample Ecommerce Dataset.

The dashboard documentation identifies this dataset as its original data source. However, the exact extraction process and lineage of the supplied CSV files have not been independently verified. The dataset contains obfuscated analytics data, including pseudonymous user identifiers.

See [final package review](docs/final_review.md) for verification results and remaining checks.
