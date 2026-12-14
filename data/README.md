# Dataset Documentation

## Original Data Source

The project is based on the Google Analytics 4 Obfuscated Sample Ecommerce Dataset.

- Provider: Google
- Platform: BigQuery Public Datasets
- Dataset ID: `bigquery-public-data.ga4_obfuscated_sample_ecommerce`
- Website: Google Merchandise Store
- Original Dataset Period: November 2020 – January 2021
- Analysis Period: November 2020

## Dataset Description

The dataset contains obfuscated Google Analytics 4 ecommerce event data, including user interactions, sessions, device information, geographic attributes, traffic sources and purchase events.

## Project Data

- `raw/raw_ga4_events.csv`: Supplied raw event records.
- `processed/`: Seven analytical CSV files consumed by the Power BI semantic model.

The Python ETL notebook transforms the raw event data into seven analytical fact and dimension tables.

## Data Provenance and Limitations

The dashboard identifies the Google Analytics 4 BigQuery sample dataset as its source.

The exact extraction query and direct lineage of the supplied CSV files have not been independently verified.

The dataset contains pseudonymous identifiers and obfuscated values.

The currency convention and separate redistribution permissions for extracted CSV files have not been confirmed.

Refer to the official Google dataset documentation for source information and dataset limitations.