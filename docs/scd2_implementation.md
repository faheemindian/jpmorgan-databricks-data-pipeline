
# SCD Type 2 Implementation

## 1. Overview

Slowly Changing Dimension Type 2 (SCD Type 2) maintains historical records when customer information changes.

In this project, SCD Type 2 is implemented using PySpark and Delta Lake.

## 2. Source Table

The Gold Customer 360 table provides the latest customer information.

`workspace.default.gold_customer_360`

## 3. Target Table

Historical customer records are stored in:

`workspace.default.dim_customer_scd2`

## 4. SCD Type 2 Columns

| Column | Description |
|---|---|
| effective_start_date | Date the record becomes active |
| effective_end_date | Date the record expires |
| is_current | Indicates the current record |

## 5. Processing Logic

1. Read customer records from the Gold table.
2. Compare incoming records with current SCD2 records.
3. Identify changed customer attributes.
4. Expire the previous current record.
5. Insert a new version with the updated values.
6. Insert new customers as current records.
7. Preserve historical records.

## 6. Example

Suppose customer 101 has a balance of 50000.

When the balance changes to 52000:

| Customer ID | Balance | Is Current |
|---|---:|---|
| 101 | 50000 | false |
| 101 | 52000 | true |

The old record is retained for historical tracking.

## 7. Benefits

- Maintains customer history.
- Tracks changes over time.
- Supports historical reporting.
- Preserves previous customer values.

## 8. Implementation Technology

- PySpark
- Delta Lake
- Delta MERGE
- Databricks
