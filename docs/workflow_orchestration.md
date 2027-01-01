
# Databricks Workflow Orchestration

## 1. Overview

Databricks Workflows is used to automate and orchestrate the end-to-end data pipeline.

The workflow executes six notebook tasks in a defined dependency order.

## 2. Workflow Name

`jpmorgan_customer_360_pipeline`

## 3. Workflow Tasks

| Task | Responsibility |
|---|---|
| bronze_ingestion | Loads source data into Bronze tables |
| silver_transformation | Cleans and transforms source data |
| incremental_loading | Performs incremental MERGE operations |
| gold_customer_360 | Builds the Customer 360 table |
| scd2_processing | Maintains historical customer records |
| data_quality | Executes data quality validations |

## 4. Task Execution Flow

```mermaid id="k7b2p1"
flowchart TD
    A[bronze_ingestion] --> B[silver_transformation]
    B --> C[incremental_loading]
    C --> D[gold_customer_360]
    D --> E[scd2_processing]
    E --> F[data_quality]
```

## 5. Dependency Management

Each task depends on the successful completion of the previous task.

This ensures that:
- Silver processing starts after Bronze ingestion.
- Gold processing starts after Silver and incremental loading.
- SCD2 runs after Gold is updated.
- Data quality checks run after SCD2 processing.

## 6. Benefits

- Automates pipeline execution.
- Maintains task dependencies.
- Simplifies monitoring.
- Reduces manual execution.
- Supports repeatable data processing.

## 7. Technology

- Databricks Workflows
- Databricks Notebooks
- PySpark
- Delta Lake
