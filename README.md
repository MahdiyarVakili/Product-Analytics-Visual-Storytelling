# Product Analytics & Visual Storytelling

### E-commerce Analytics | Power BI | DAX | Python | Data Modeling | Customer Analytics

An end-to-end e-commerce analytics case study built with Power BI and Python, focused on understanding customer behavior, conversion performance, revenue, engagement, acquisition, retention, and customer segmentation.

The project transforms Google Analytics 4 event-level data into a structured analytical data model and a Persian-language interactive Power BI report, supported by a reproducible Python ETL pipeline, independent data validation, and detailed technical documentation.

**Author:** Mahdiyar Vakili

---

## Project Highlights

| Component | Description |
|---|---|
| Power BI Report | 10 pages (9 visible + 1 hidden drill-through page) |
| DAX | 83 explicit measures |
| Data Model | 2 fact tables and 5 shared dimensions |
| Visualizations | 273 visual definitions |
| Customer Analytics | RFM segmentation |
| Retention | Cohort-based D1–7 and D8–14 analysis |
| Data Engineering | Python-based ETL pipeline |
| Data Quality | 27 independent CSV integrity checks passed |
| Documentation | Technical documentation and Persian case study |

---

## Dashboard Preview

The Power BI report provides an interactive overview of e-commerce performance, customer behavior, acquisition channels, revenue, customer segmentation, and retention.

The report interface and visual labels are primarily in Persian. The accompanying technical documentation is in English.

### 1. Executive Overview

High-level business performance, revenue trends, sessions, users, and conversion metrics.

<p align="center">
  <img src="assets/screenshots/01_executive_overview.png" width="900" alt="Executive Overview">
</p>

### 2. Customer Purchase Journey

Conversion funnel analysis, checkout behavior, stage overlap, and customer drop-off across purchase stages.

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

Additional dashboard screenshots are available in `assets/screenshots/`.

---

## Report Pages

The report contains ten pages: nine visible pages and one hidden city detail page.

| Page | Analytical Focus |
|---|---|
| Executive Overview | Overall business performance and core KPIs |
| Purchase Journey | Funnel stages and conversion drop-offs |
| Customer Segmentation | RFM scores and customer segments |
| Customer Retention | Cohort-based customer retention |
| Revenue & Sales | Revenue trends and monetization |
| User Engagement | Session duration and activity patterns |
| Acquisition Channels | Traffic sources, revenue share, and conversion |
| Devices | Device category and operating system performance |
| Geography | Country-level conversion and revenue analysis |
| City Details | Hidden city-level drill-through analysis |

The report includes 273 visual definitions and 10 bookmark definitions.

See [Report Design](docs/report_design.md) for the visual inventory and actual field bindings.

---

## Key Analytical Results

**Observation Period:** November 1–30, 2020

**Calculation Basis:** Independent CSV calculations, without report filters. These are baseline observations, not a live Power BI engine evaluation.

| KPI | Observed Value |
|---|---:|
| Total Events | 274,498 |
| Total Sessions | 107,210 |
| Distinct Users | 78,738 |
| Purchase Events | 2,054 |
| Purchasing Users | 1,532 |
| Purchase Sessions | 1,617 |
| Session Conversion Rate | 1.51% |
| User Conversion Rate | 1.95% |
| Recorded Revenue | 144,260 |
| Purchase Revenue Coverage | 97.27% |

**Important:** Revenue currency has not been independently verified. Purchase revenue coverage represents the proportion of purchase events with a nonblank recorded revenue value (1,998 out of 2,054). It does not represent the percentage of total monetary revenue captured.

### Key Observations

- A considerable number of checkout sessions have no corresponding add-to-cart event.
- Many sessions contain only one recorded event.
- Some purchase events have missing revenue values.
- Mobile conversion is slightly higher than desktop in the observed sample.
- Acquisition and geographic comparisons require consideration of traffic mix and revenue coverage.

For detailed calculations, evidence, and conditional recommendations, see [Business Insights](docs/business_insights.md).

---

## Business Questions

The report addresses several product and business analytics questions.

| Analytical Area | Business Question |
|---|---|
| Executive Performance | How much activity, conversion, and recorded revenue are observed? |
| Revenue | How does recorded revenue vary across dates and traffic sources? |
| Conversion Funnel | Where do sessions lack expected purchase-stage events? |
| Engagement | How do session duration and activity vary by customer and device? |
| Customer Segmentation | Which customers show recent, repeated, or high-value purchasing behavior? |
| Retention | Do first-observed customer cohorts return within days 1–7 or 8–14? |
| Device Analytics | How do conversion and engagement differ across devices? |
| Geography | Which countries show relative conversion and monetization opportunities? |
| Acquisition | Which traffic sources have a higher revenue share relative to session share? |

See [Business Requirements](docs/business_requirements.md) for the complete analytical scope and its boundaries.

---

## Data Model & Architecture

The semantic model follows a fact constellation design.

### Model Components

**Fact Tables**

- `Fact_Events` — event-level behavioral data.
- `Fact_Sessions` — session-level aggregated behavioral data.

**Shared Dimensions**

- `Dim_Customers`
- `Dim_Date`
- `Dim_Device`
- `Dim_Geography`
- `Dim_Traffic`

The model also contains a disconnected calculated `Funnel_Stages` selector and system-generated local date tables.

The five shared dimensions filter both fact tables. The two fact tables do not have a direct physical relationship.

### Model Characteristics

- 2 fact tables
- 5 shared dimensions
- 10 shared dimension-to-fact relationships
- 83 explicit DAX measures
- Import-mode CSV data sources
- A shared Power Query `DataFolder` parameter

See [Data Model Documentation](docs/data_model.md) and [Data Dictionary](docs/data_dictionary.md).

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Power BI Desktop | Interactive reporting and visualization |
| DAX | Business metrics and analytical calculations |
| PBIP | Power BI project structure |
| PBIR | Report definition format |
| TMDL | Semantic model definitions |
| Python | Data processing and validation |
| Pandas | Data transformation and integrity checks |
| NumPy | Numerical operations |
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
│       ├── Dim_Customers.csv
│       ├── Dim_Date.csv
│       ├── Dim_Device.csv
│       ├── Dim_Geography.csv
│       ├── Dim_Traffic.csv
│       ├── Fact_Events.csv
│       └── Fact_Sessions.csv
│
├── docs/
│   ├── business_requirements.md
│   ├── data_dictionary.md
│   ├── data_model.md
│   ├── kpi_definitions.md
│   ├── report_design.md
│   ├── business_insights.md
│   ├── data_validation.md
│   ├── validation_and_limitations.md
│   ├── final_review.md
│   └── Product_Analytics_Case_Study_FA.docx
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

**Distribution note:**

The seven processed CSV files are included in the repository.

The raw event CSV and complete Power BI PBIP project are distributed separately through GitHub Releases.

The `data/raw/` directory must be created locally when downloading the raw dataset.

---

## Downloads

The complete Power BI project and supplied raw event dataset are available in the GitHub Release.

### Latest Release: v1.0.0

**[Download Project Files – GitHub Releases](https://github.com/MahdiyarVakili/Product-Analytics-Visual-Storytelling/releases/tag/v1.0.0)**

| File | Description |
|---|---|
| `powerbi.zip` | Complete Power BI PBIP project, including Report and Semantic Model definitions |
| `raw_ga4_events.csv` | Supplied raw GA4 event extract |

GitHub also provides automatically generated source code archives. The two assets above are the primary project files.

---

## Getting Started

### Requirements

To inspect and run the complete project:

- Windows
- Power BI Desktop with PBIP/PBIR/TMDL support
- Python 3.13 (tested environment: Python 3.13.5)
- Dependencies listed in `requirements.txt`

### Step 1. Download the Repository

Download the repository using:

`Code → Download ZIP`

Extract it into a local folder.

### Step 2. Download the Power BI Project

Download `powerbi.zip` from [Release v1.0.0](https://github.com/MahdiyarVakili/Product-Analytics-Visual-Storytelling/releases/tag/v1.0.0).

Extract the archive into the repository root.

The resulting structure should contain:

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

The seven source queries share this parameter.

### Step 4. Open and Refresh the Report

Open:

```text
powerbi/ProductAnalytics.pbip
```

using Power BI Desktop.

Enable the required preview features if your Power BI version requires them.

Refresh the report and approve local data source access if prompted.

### Step 5. Review the Results

Compare the unfiltered report figures with the independent CSV calculations documented in:

- [Data Validation](docs/data_validation.md)
- [Business Insights](docs/business_insights.md)
- [Validation and Limitations](docs/validation_and_limitations.md)

**Important:** The local Power BI cache and settings are excluded from the clean project package. A refresh is required to populate the report from the supplied CSV files.

The PBIP project was successfully opened and refreshed in the author's Windows environment. Other users may need to configure their local data paths before refreshing.

---

## Independent Data Validation

The project includes a read-only Python validation script.

It independently checks the supplied raw and processed CSV files. It does not execute DAX or replace Power BI engine validation.

### Step 1. Download the Raw Dataset

Download `raw_ga4_events.csv` from [Release v1.0.0](https://github.com/MahdiyarVakili/Product-Analytics-Visual-Storytelling/releases/tag/v1.0.0).

Create the following directory if it does not exist:

```text
data/raw/
```

Place the downloaded file here:

```text
data/raw/raw_ga4_events.csv
```

### Step 2. Install Dependencies

From the repository root:

```bash
python -m pip install -r requirements.txt
```

### Step 3. Run Validation

```bash
python scripts/validate_data.py
```

### Validation Coverage

The validation script checks:

- Primary key uniqueness and completeness
- Foreign key integrity
- Dimension-to-fact references
- Event and session key consistency
- Raw and processed event count reconciliation
- Recorded revenue reconciliation
- Per-session event count consistency
- Session duration integrity
- Purchase funnel stage counts and flags

**Validation Result:** All 27 independent CSV integrity checks passed during project validation.

See [Data Validation](docs/data_validation.md) for the complete test results.

---

## Rebuild Model Inputs (Optional)

The supplied Jupyter Notebook reconstructs all seven model input tables from the supplied raw event CSV.

### Requirements

- Python 3.13
- Pandas 2.2.3
- NumPy 2.3.5
- JupyterLab

The tested dependencies are listed in `requirements.txt`.

### Instructions

1. Download `raw_ga4_events.csv` from
