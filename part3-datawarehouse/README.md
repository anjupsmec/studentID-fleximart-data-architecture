# Part 3: Data Warehouse & Analytics

## Overview
This module builds a data warehouse for FlexiMart to analyze historical sales data.  
It includes:

- Star schema design (fact_sales, dim_date, dim_product, dim_customer).  
- Data insertion into the warehouse.  
- OLAP analytical queries (drill-down, top products, customer segmentation).

---

## Files
- `star_schema_design.md` - Star schema design and sample data flow.  
- `warehouse_schema.sql` - Table creation statements.  
- `warehouse_data.sql` - Sample data insertion.  
- `analytics_queries.sql` - OLAP queries for sales analysis.

---

## How to Run

# Create warehouse and insert data
mysql -u root -p fleximart_dw < warehouse_schema.sql
mysql -u root -p fleximart_dw < warehouse_data.sql

# Execute analytical queries
mysql -u root -p fleximart_dw < analytics_queries.sql


## Key Analytics
Monthly sales drill-down (Year → Quarter → Month).
Top 10 products by revenue with revenue percentage.
Customer segmentation: High, Medium, Low value customers.