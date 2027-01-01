
# JPMorgan Customer 360 Data Pipeline

An end-to-end Data Engineering project built using Databricks, PySpark and Delta Lake.

## Project Architecture

Five source systems:
- MySQL
- Teradata
- SAP HANA
- Salesforce CRM
- POS

Data processing flow:

Source CSV Files → Bronze → Silver → Incremental Loading → Gold Customer 360 → SCD Type 2 → Data Quality

## Key Features

- Multi-source data ingestion
- Medallion architecture
- Delta Lake MERGE operations
- Incremental data processing
- SCD Type 2 historical tracking
- Automated data quality checks
- Databricks workflow orchestration

## Technology Stack

Python | PySpark | Databricks | Delta Lake | SQL | Unity Catalog | GitHub

## Documentation

- [Architecture](architecture.md)
- [Project Overview](docs/project_overview.md)
- [Data Pipeline Flow](docs/data_pipeline_flow.md)
- [SCD Type 2](docs/scd2_implementation.md)
- [Data Quality](docs/data_quality.md)
- [Workflow Orchestration](docs/workflow_orchestration.md)

## Main Output Tables

- `workspace.default.gold_customer_360`
- `workspace.default.dim_customer_scd2`
- `workspace.default.final_data_quality_report`

## Repository

https://github.com/faheemindian/jpmorgan-databricks-data-pipeline
