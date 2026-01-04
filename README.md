# FlexiMart Data Architecture Project

**Student Name:** Anju P S  
**Student ID:** BITSoM_BA_25071351
**Email:** anjupsmec@gmail.com
**Date:** 06-01-2026

---

## Project Overview
This project demonstrates end-to-end data architecture for FlexiMart, including:**

1. ETL pipeline from CSV files to a relational database (SQLite).  
2. Business queries for insights on customers, products, and sales.  
3. NoSQL analysis using MongoDB for diverse product catalogs.  
4. Data warehouse implementation with star schema and OLAP analytics.

---

## Repository Structure
studentID-fleximart-data-architecture/
│
├── README.md
├── .gitignore
├── data/
├── part1-database-etl/
├── part2-nosql/
└── part3-datawarehouse/


---

## Technologies Used
- Python 3.x, pandas, sqlite3
- SQL (SQLite / MySQL optional)
- MongoDB 6.0

---

## Setup Instructions

### Install Python Dependencies
pip install -r part1-database-etl/requirements.txt

### Part 1: ETL Pipeline & Business Queries
python part1-database-etl/etl_pipeline.py
sqlite3 fleximart.db < part1-database-etl/business_queries.sql

### Part 2: NoSQL Analysis
mongosh < part2-nosql/mongodb_operations.js

### Part 3: Data Warehouse & Analytics
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_schema.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/warehouse_data.sql
mysql -u root -p fleximart_dw < part3-datawarehouse/analytics_queries.sql

### Key Learnings
Building ETL pipelines with data cleansing and validation.
Designing relational, NoSQL, and star schema databases.
Writing business and analytical queries using SQL and MongoDB.

### Challenges Faced
Handling missing and inconsistent CSV data.
Adapting relational schema for flexible NoSQL requirements.
Aggregating and analyzing historical sales patterns efficiently.


