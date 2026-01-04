##  Part 1: Database ETL

## Overview
This module implements the ETL pipeline that:

- Loads raw CSV files (`customers_raw.csv`, `products_raw.csv`, `sales_raw.csv`) into SQLite database (`fleximart.db`).  
- Cleans, deduplicates, and normalizes the data.  
- Generates a data quality report (`data_quality_report.txt`) for verification.  

---

## Files
- `etl_pipeline.py` - Main ETL script.  
- `schema_documentation.md` - Relational schema and 3NF explanation.  
- `business_queries.sql` - SQL queries for customer and product analysis.  
- `data_quality_report.txt` - Generated during ETL run.  
- `requirements.txt` - Python dependencies.

---

## How to Run

# Run the ETL pipeline
python etl_pipeline.py

# Check data quality report
cat data_quality_report.txt

### Data Sources
data/customers_raw.csv
data/products_raw.csv
data/sales_raw.csv

### Key Features
Deduplication and data normalization.
Automatic generation of data_quality_report.txt.
Tables created: customers, products, orders, order_items.