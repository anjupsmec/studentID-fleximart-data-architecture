# Part 2: NoSQL Database Analysis

## Overview
This module evaluates MongoDB for handling FlexiMart’s diverse product catalog.  
It includes:

- Theoretical analysis of NoSQL vs RDBMS.  
- Practical MongoDB operations: CRUD, aggregations, and analytics.

---

## Files
- `nosql_analysis.md` - Theory report (RDBMS limitations, NoSQL benefits, trade-offs).  
- `mongodb_operations.js` - MongoDB operations (load data, query, aggregation, update).  
- `products_catalog.json` - Sample product catalog.

---

## How to Run
# Execute MongoDB operations
mongosh < mongodb_operations.js


## Key Features Implemented
Load JSON products into MongoDB.
Query products by category and price.
Aggregate ratings to find top-rated products.
Insert new reviews and calculate average prices per category.

