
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




## Project Architecture

This project implements an end-to-end customer data engineering pipeline using **Databricks, PySpark, Delta Lake, and GitHub Actions**.

### Architecture Flow

```text
+--------------------------------------------------+
|                 SOURCE SYSTEMS                   |
|                                                  |
| MySQL | Teradata | SAP HANA | Salesforce | POS   |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|                  BRONZE LAYER                    |
|           Raw Data Ingestion (Delta Lake)        |
|       Source Tracking & Ingestion Timestamp      |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|                  SILVER LAYER                    |
|       Data Cleaning | Deduplication              |
|       Schema Validation | Incremental MERGE      |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|                   GOLD LAYER                     |
|              Customer 360 Dataset                |
|          Banking & POS Aggregations              |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|                  SCD TYPE 2                      |
|         Historical Data Tracking                 |
|         Effective Dates | Current Flag           |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|              DATA QUALITY & TESTING              |
|       Duplicate | Null | Negative Checks         |
|              Pytest Unit Tests                   |
+--------------------------------------------------+
                       |
                       v
+--------------------------------------------------+
|               GITHUB ACTIONS CI                  |
|             Automated Test Execution             |
+--------------------------------------------------+
```

### Technology Stack

- **Processing:** Databricks, PySpark
- **Storage:** Delta Lake, Unity Catalog Volumes
- **Architecture:** Medallion Architecture
- **Transformation:** Incremental MERGE, SCD Type 2
- **Testing:** Pytest
- **CI/CD:** GitHub Actions
- **Version Control:** Git and GitHub


# Pipeline Execution Screenshots

This folder contains screenshots documenting the JPMorgan Customer 360 Databricks pipeline.

## Screenshots

| Screenshot | Description |
|---|---|
| pipeline_execution.png | Databricks workflow execution showing all six pipeline tasks |
| bronze_layer.png | Bronze ingestion results |
| silver_layer.png | Silver transformation results |
| gold_layer.png | Gold Customer 360 output |
| scd2_output.png | SCD Type 2 historical records |
| data_quality_report.png | Data quality validation results |

**Note:** Screenshots will be added as execution evidence becomes available.
