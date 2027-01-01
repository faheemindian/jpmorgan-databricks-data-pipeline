
# JPMorgan Databricks Data Pipeline

## Project Overview
This project builds a Customer 360 data pipeline using Databricks and Delta Lake.

## Source Systems
1. MySQL
2. Teradata
3. SAP HANA
4. Salesforce CRM
5. POS System

## Architecture Flow

```mermaid
flowchart TD
    A[MySQL] --> F[Source CSV Files]
    B[Teradata] --> F
    C[SAP HANA] --> F
    D[Salesforce CRM] --> F
    E[POS System] --> F

    F --> G[Unity Catalog Volume]
    G --> H[Bronze - Raw Delta Tables]
    H --> I[Silver - Cleaned Delta Tables]
    I --> J[Incremental Loading - MERGE]
    J --> K[Gold - Customer 360]

    K --> L[SCD Type 2 Historical Tracking]
    I --> M[Data Quality Validation]
    K --> N[Analytics and Reporting]
    
    O[Databricks Workflows] -.-> H
    O -.-> I
    O -.-> J
    O -.-> K
    O -.-> L
    O -.-> M
```

## Medallion Architecture

### Bronze Layer
- Loads raw data from five source systems.
- Adds source_system and ingestion_timestamp.
- Stores data in Delta tables.

### Silver Layer
- Cleans and transforms source data.
- Removes duplicate records.
- Validates required fields.
- Uses Delta MERGE for upsert operations.

### Gold Layer
- Creates a unified Customer 360 table.
- Combines customer, banking, account and POS information.
- Calculates transaction totals and counts.

## Incremental Loading
- Uses Delta MERGE to insert new records and update changed records.
- Avoids unnecessary updates when values have not changed.

## SCD Type 2
- Maintains historical customer records.
- Expires old records when tracked attributes change.
- Inserts new current versions.

## Data Quality
- Checks duplicate records.
- Checks null primary keys.
- Checks missing business fields.
- Checks negative numeric values.
- Generates a PASS/FAIL report.

## Workflow Orchestration

The Databricks workflow contains six tasks:

1. bronze_ingestion
2. silver_transformation
3. incremental_loading
4. gold_customer_360
5. scd2_processing
6. data_quality

## Technologies
- Python
- PySpark
- Databricks
- Delta Lake
- Unity Catalog
- SQL
- Git and GitHub
