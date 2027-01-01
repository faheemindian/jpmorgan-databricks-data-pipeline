
# JPMorgan Customer 360 Data Pipeline

## 1. Project Overview

This project implements an end-to-end data engineering pipeline using Databricks, PySpark and Delta Lake.

The goal is to integrate customer data from five source systems and build a unified Customer 360 view.

## 2. Business Objective

- Integrate data from multiple source systems.
- Build a centralized customer view.
- Process new and changed records incrementally.
- Maintain historical customer changes using SCD Type 2.
- Improve data reliability through automated data quality checks.

## 3. Source Systems

| Source | Data |
|---|---|
| MySQL | Customer details |
| Teradata | Banking transactions |
| SAP HANA | Account information |
| Salesforce CRM | Customer contact details |
| POS | Purchase transactions |

## 4. Technology Stack

- Databricks
- PySpark
- Python
- Delta Lake
- Unity Catalog
- SQL
- Databricks Workflows
- Git and GitHub

## 5. Data Architecture

The pipeline follows the Medallion Architecture:

- Bronze: Raw source data ingestion.
- Silver: Data cleaning, validation and deduplication.
- Gold: Integrated Customer 360 business table.

## 6. Key Features

- Multi-source data integration.
- Incremental loading using Delta MERGE.
- SCD Type 2 historical tracking.
- Automated data quality validation.
- Databricks workflow orchestration.

## 7. Final Output

The Gold table is:

`workspace.default.gold_customer_360`

The historical dimension table is:

`workspace.default.dim_customer_scd2`

The final data quality report is:

`workspace.default.final_data_quality_report`

## 8. Project Outcome

The pipeline creates a unified customer view, supports incremental updates, preserves historical customer versions and reports data quality results.
