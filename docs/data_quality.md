
# Data Quality Framework

## 1. Overview

The data quality framework validates Silver layer tables to ensure data accuracy, completeness and consistency.

It is implemented using PySpark.

## 2. Data Quality Checks

### Duplicate Records
Checks whether duplicate primary keys exist in each Silver table.

### Null Primary Keys
Checks whether required primary key columns contain NULL values.

### Missing Business Fields
Checks required business columns for missing values.

### Negative Values
Checks numeric columns where negative values are not allowed.

## 3. Tables Validated

| Silver Table | Primary Key |
|---|---|
| silver_mysql | customer_id |
| silver_teradata | transaction_id |
| silver_sap_hana | account_id |
| silver_salesforce | customer_id |
| silver_pos | pos_transaction_id |

## 4. PASS / FAIL Rules

A table receives PASS when all four checks return zero issues:

- Duplicate records = 0
- Null primary keys = 0
- Missing business fields = 0
- Negative values = 0

Otherwise, the result is FAIL.

## 5. Data Quality Report

The final report contains:

- table_name
- total_records
- duplicate_records
- null_keys
- null_business_fields
- negative_values
- quality_status

## 6. Target Table

`workspace.default.final_data_quality_report`

## 7. Benefits

- Detects duplicate records.
- Identifies missing mandatory information.
- Detects invalid negative values.
- Improves data reliability.
- Provides measurable PASS / FAIL results.
