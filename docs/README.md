# Project documentation

Documentation of the supplied Power BI Project (PBIP), based on its TMDL semantic model and PBIR report definitions. English documentation accompanies a Persian-language report.

| File | Purpose |
|---|---|
| [business_requirements.md](business_requirements.md) | Analytical scope and intended business questions |
| [data_dictionary.md](data_dictionary.md) | Imported schema and calculated columns |
| [data_model.md](data_model.md) | Relationships, grain, import and attribution design |
| [kpi_definitions.md](kpi_definitions.md) | Complete DAX measure reference and interpretation |
| [report_design.md](report_design.md) | Report pages and actual visual field bindings |
| [business_insights.md](business_insights.md) | Observed CSV-level findings and conditional recommendations |
| [data_validation.md](data_validation.md) | Executed CSV audit and reproducibility |
| [Product_Analytics_Case_Study_FA.docx](Product_Analytics_Case_Study_FA.docx) | Persian case study |
| [validation_and_limitations.md](validation_and_limitations.md) | Known caveats and remaining Desktop validation tests |

The raw and seven processed CSVs are included. Independent CSV checks and aggregate findings are documented in [data_validation.md](data_validation.md). The dashboard identifies the Google Analytics 4 Obfuscated Sample Ecommerce Dataset, hosted on Google BigQuery Public Datasets, as its original data source. The supplied ETL notebook reconstructs the seven model input tables from the available raw CSV.

See [final package review](final_review.md) for the final verification results.



