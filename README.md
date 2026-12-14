# Product Analytics & Visual Storytelling

### E-commerce Analytics | Power BI | DAX | Python | Customer Behavior

A comprehensive Power BI case study exploring e-commerce performance, customer behavior, conversion, revenue, engagement, retention, and customer segmentation.

This project transforms raw Google Analytics 4 event data into an interactive, multi-page analytical report, supported by a reproducible Python ETL pipeline, a structured analytical data model, and independent data validation.

**Project Highlights**

- 10 interactive Power BI report pages
- 83 DAX measures
- 2 fact tables and 5 shared dimensions
- RFM customer segmentation
- Cohort-based retention analysis
- Python-based ETL and data validation
- 27 independent CSV integrity checks passed

---

## Dashboard Preview

The report provides an interactive overview of e-commerce performance, customer behavior, acquisition channels, revenue, segmentation, and retention.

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

---

## Key Analytical Results

**Observation Period:** November 1–30, 2020  
**Calculation Basis:** Independent CSV calculations, without filters.

| KPI | Observed Value |
|---|---:|
| Events | 274,498 |
| Sessions | 107,210 |
| Users | 78,738 |
| Purchase Sessions | 1,617 |
| Session Conversion Rate | 1.51% |
| Recorded Revenue | 144,260 |
| Purchase Revenue Coverage | 97.27% |

**Important observations:**

- The data contain checkout paths without corresponding cart events.
- A considerable number of sessions contain only one event.
- The currency associated with recorded revenue has not been independently verified.
- All 27 independent CSV integrity checks passed.

For detailed evidence and interpretation, see [Business Insights](docs/business_insights.md).

---

## Project Architecture

The project combines a Power BI semantic model, Python-based data preparation, independent validation, and technical documentation.

### Analytical Data Model

The semantic model follows a fact constellation design consisting of:

- 2 fact tables
- 5 shared dimensions
- 83 DAX measures

The model supports analysis across customer behavior, sessions, acquisition, devices, geography, revenue, and retention.

See [Data Model Documentation](docs/data_model.md).

### Technology Stack

| Technology | Purpose |
|---|---|
| Power BI Desktop | Interactive reporting and visualization |
| DAX | Business metrics and analytical calculations |
| PBIP / PBIR / TMDL | Power BI project and semantic model definitions |
| Python | Data processing and validation |
| Pandas | Data transformation and integrity checks |
| Jupyter Notebook | Reproducible ETL workflow |
| PowerShell | Local data path configuration |
| CSV | Analytical data storage |

---

## Repository Structure

```text
Product-Analytics-Visual-Storytelling/
│
├── assets/
│   └── screenshots/
│
├── data/
│   └── processed/
│
├── docs/
│
├── notebooks/
│   └── Ecommerce_Product_BI.ipynb
│
├── scripts/
│   ├── configure_data_path.ps1
│   └── validate_data.py
│
├── requirements.txt
└── README.md
```

**Note:** The complete Power BI project and the original raw dataset are distributed separately through GitHub Releases to keep the main repository manageable.

---

## Downloads

The complete project package and original raw dataset are available in the GitHub Release.

### Latest Release: v1.0.0

[Download Project Files – GitHub Releases](https://github.com/MahdiyarVakili/Product-Analytics-Visual-Storytelling/releases/tag/v1.0.0)

| File | Description |
|---|---|
| `powerbi.zip` | Complete Power BI PBIP project, including Report and Semantic Model definitions |
| `raw_ga4_events.csv` | Original raw GA4 event dataset |

GitHub also provides automatically generated source code archives. The two files listed above are the primary project assets.

---

## Open and Refresh the Power BI Project

**Requirements:** Windows and a compatible version of Power BI Desktop supporting PBIP, PBIR, and TMDL.

### Step 1. Download the Repository

Download the repository using the GitHub Code → Download ZIP option and extract it to a local folder.

### Step 2. Download the Power BI Project

Download `powerbi.zip` from [Release v1.0.0](https://github.com/MahdiyarVakili/Product-Analytics-Visual-Storytelling/releases/tag/v1.0.0).

Extract the archive into the repository root.

The archive contains the `powerbi/` directory, which restores the following structure:

```text
powerbi/
│
├── ProductAnalytics.pbip
│
├── ProductAnalytics.Report/
│
└── ProductAnalytics.SemanticModel/
```

### Step 3. Configure the Local Data Path

Close Power BI Desktop before configuring the source path.

Open PowerShell in the repository root and run:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File .\scripts\configure_data_path.ps1
```

Review the included script before execution.

The script updates the `DataFolder` expression to point to the extracted `data\processed` directory.

Alternatively, manually update the folder path in:

```text
powerbi/ProductAnalytics.SemanticModel/definition/expressions.tmdl
```

The bundled default path is:

```text
C:\PowerBI_Product_Analytics\data\processed
```

### Step 4. Open and Refresh

Open:

```text
powerbi/ProductAnalytics.pbip
```

using Power BI Desktop.

Enable the required preview features if your Power BI version requires them.

Refresh the report and approve local data source access if prompted.

### Step 5. Validate the Results

Compare the unfiltered report figures with the independent calculations documented in:

- [Data Validation](docs/data_validation.md)
- [Validation and Limitations](docs/validation_and_limitations.md)

The seven source queries share the `DataFolder` parameter. When moving the repository, reconfigure the path before refreshing.

**Important:** The local Power BI cache and local settings are intentionally excluded. A data refresh is required to populate the report.

The PBIP project was successfully opened and refreshed in Power BI Desktop in the author's Windows environment. Other users may need to configure their local data paths before refreshing.

---

## Independent Data Validation

The project includes a read-only Python validation script.

### Requirements

Python 3 and Pandas.

### Run Validation

From the repository root:

```bash
python scripts/validate_data.py
```

The validation checks:

- Primary and foreign keys
- Relationships between analytical tables
- Revenue reconciliation
- Per-session event counts
- Purchase stage flags

All 27 independent CSV integrity checks passed during project validation.

---

## Rebuild Model Inputs (Optional)

The supplied Jupyter Notebook reconstructs all seven model input tables from the original raw CSV dataset.

### Requirements

Python 3.13 and the dependencies listed in `requirements.txt`.

### Instructions

1. Download `raw_ga4_events.csv` from the GitHub Release.
2. Place the raw dataset in the project's `data/raw/` directory.
3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

4. Start Jupyter Lab:

```bash
jupyter lab
```

5. Open:

```text
notebooks/Ecommerce_Product_BI.ipynb
```

6. Run all cells in order.

The notebook writes reconstructed outputs to:

```text
data/processed_rebuilt/
```

The original `data/processed/` baseline is protected.

The final notebook cell compares exact CSV field values against the supplied baseline.

Keep the original baseline inputs unless an intentional model update is required.

---

## Documentation

Detailed project documentation is available in the `docs/` directory.

| Document | Description |
|---|---|
| [Documentation Index](docs/README.md) | Documentation overview |
| [Business Insights](docs/business_insights.md) | Analytical findings and business interpretation |
| [Data Model](docs/data_model.md) | Model architecture and relationships |
| [KPI Definitions](docs/kpi_definitions.md) | Business metrics and DAX definitions |
| [Report Design](docs/report_design.md) | Dashboard design and report structure |
| [Data Validation](docs/data_validation.md) | Independent validation results |
| [Validation and Limitations](docs/validation_and_limitations.md) | Methodological limitations |
| [Final Package Review](docs/final_review.md) | Final verification and package review |

---

## Data Source, Rights and Privacy

The project uses the Google Analytics 4 Obfuscated Sample Ecommerce Dataset, hosted through the Google BigQuery Public Datasets program.

| Attribute | Description |
|---|---|
| Original Dataset | `ga4_obfuscated_sample_ecommerce` |
| Provider | Google |
| Website | Google Merchandise Store |
| Analysis Period | November 2020 |
| Source | Google Analytics 4 BigQuery Sample Ecommerce Dataset |

The dataset contains obfuscated analytics data, including pseudonymous user identifiers.

The dashboard documentation identifies this dataset as its original data source. However, the exact extraction process and lineage of the supplied CSV files have not been independently verified.

The original dataset's applicable terms and permissions should be reviewed before redistributing its extracted data.

---

## Project Status

Version: `v1.0.0`

The Power BI project was successfully opened and refreshed in the author's local Windows environment.

The supplied analytical inputs passed all 27 independent integrity checks.

This repository is intended to provide a reproducible analytical case study, including its Power BI report definitions, data preparation workflow, validation scripts, and supporting documentation.
