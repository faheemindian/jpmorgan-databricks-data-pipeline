
# Data Pipeline Flow

## 1. Source Data

The pipeline integrates data from five systems:

- MySQL – Customer information
- Teradata – Banking transactions
- SAP HANA – Account details
- Salesforce CRM – Customer contacts
- POS – Purchase transactions

Source CSV files are stored in a Databricks Unity Catalog Volume.

## 2. Bronze Layer

- Reads source CSV files using PySpark.
- Adds source_system and ingestion_timestamp.
- Stores raw data as Delta tables.

Tables:
- bronze_mysql
- bronze_teradata
- bronze_sap_hana
- bronze_salesforce
- bronze_pos

## 3. Silver Layer

- Cleans source records.
- Removes duplicate keys.
- Validates required columns.
- Standardizes values.
- Uses Delta MERGE for insert and update operations.

Tables:
- silver_mysql
- silver_teradata
- silver_sap_hana
- silver_salesforce
- silver_pos

## 4. Incremental Loading

The incremental loading task uses Delta MERGE to:

- Insert new customer records.
- Update changed customer records.
- Avoid unnecessary updates when tracked values are unchanged.

## 5. Gold Layer

The Gold layer joins customer information from the Silver tables.

It combines:
- Customer details
- Account information
- Contact information
- Banking transaction totals and counts
- POS spending totals and counts

Final table:

`workspace.default.gold_customer_360`

## 6. SCD Type 2

The SCD2 process:

- Compares Gold records with current historical records.
- Expires old versions when tracked attributes change.
- Inserts new current versions.
- Preserves historical records.

Table:

`workspace.default.dim_customer_scd2`

## 7. Data Quality

The pipeline validates:

- Duplicate records
- Null primary keys
- Missing required business fields
- Negative numeric values

The results are stored in:

`workspace.default.final_data_quality_report`

## 8. Workflow Execution

Databricks Workflows executes six dependent tasks:

1. bronze_ingestion
2. silver_transformation
3. incremental_loading
4. gold_customer_360
5. scd2_processing
6. data_quality
