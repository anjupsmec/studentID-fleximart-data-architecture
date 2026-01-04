# FlexiMart Data Warehouse - Star Schema Design

## Section 1: Schema Overview

### FACT TABLE: `fact_sales`
**Grain:** One row per product per order line item  
**Business Process:** Sales transactions  

**Measures (Numeric Facts):**
- `quantity_sold`: Number of units sold  
- `unit_price`: Price per unit at time of sale  
- `discount_amount`: Discount applied on the product (if any)  
- `total_amount`: Final amount for the line item (`quantity_sold × unit_price - discount_amount`)  

**Foreign Keys:**
- `date_key` → `dim_date`  
- `product_key` → `dim_product`  
- `customer_key` → `dim_customer`  

---

### DIMENSION TABLE: `dim_date`
**Purpose:** Date dimension for time-based analysis  
**Type:** Conformed dimension  

**Attributes:**
- `date_key` (PK): Surrogate key, integer in YYYYMMDD format  
- `full_date`: Actual date  
- `day_of_week`: Monday, Tuesday, etc.  
- `month`: 1-12  
- `month_name`: January, February, etc.  
- `quarter`: Q1, Q2, Q3, Q4  
- `year`: 2023, 2024, etc.  
- `is_weekend`: Boolean (True if Saturday/Sunday)  

---

### DIMENSION TABLE: `dim_product`
**Purpose:** Product details for analytical reporting  

**Attributes:**
- `product_key` (PK): Surrogate key  
- `product_id`: Original product identifier from source  
- `product_name`: Name of the product  
- `category`: Product category (Electronics, Fashion, etc.)  
- `subcategory`: Product subcategory  
- `brand`: Brand name  
- `price`: Current price  
- `stock_quantity`: Quantity available in stock  
- `warranty_months`: Warranty period (if applicable)  

---

### DIMENSION TABLE: `dim_customer`
**Purpose:** Customer details for sales analytics  

**Attributes:**
- `customer_key` (PK): Surrogate key  
- `customer_id`: Original customer identifier from source  
- `first_name`: Customer first name  
- `last_name`: Customer last name  
- `email`: Customer email address  
- `phone`: Contact number  
- `city`: Customer city  
- `registration_date`: Date of registration  

---

## Section 2: Design Decisions

**Granularity:**  
- Chose **transaction line-item level** because it allows analysis at the product level for each order. This enables detailed drill-down (e.g., product sales per city, per month) and roll-up (e.g., total revenue per month or category).  

**Surrogate Keys:**  
- Surrogate keys are used instead of natural keys to maintain **consistency and uniqueness** in the warehouse. This avoids issues with changing source IDs or duplicate entries and improves query performance.  

**Support for OLAP Operations:**  
- Fact table and dimension tables are designed to enable **slice-and-dice**, **drill-down**, and **roll-up** operations efficiently. Aggregations on measures (total sales, quantity) can be computed quickly across different dimensions (time, product, customer).  

---

## Section 3: Sample Data Flow

**Source Transaction:**

**Data Warehouse Representation:**

**fact_sales**
| date_key  | product_key | customer_key | quantity_sold | unit_price | discount_amount | total_amount |
|-----------|------------|-------------|---------------|------------|----------------|--------------|
| 20240115  | 5          | 12          | 2             | 50000      | 0              | 100000       |

**dim_date**
| date_key  | full_date   | day_of_week | month | month_name | quarter | year | is_weekend |
|-----------|------------|-------------|-------|------------|---------|------|------------|
| 20240115  | 2024-01-15 | Monday      | 1     | January    | Q1      | 2024 | False      |

**dim_product**
| product_key | product_id | product_name | category   | subcategory | brand  | price  | stock_quantity | warranty_months |
|------------|------------|--------------|-----------|------------|--------|--------|----------------|----------------|
| 5          | P007       | Laptop       | Electronics | Laptops    | HP     | 50000  | 60             | 12             |

**dim_customer**
| customer_key | customer_id | first_name | last_name | email          | phone       | city  | registration_date |
|-------------|------------|------------|-----------|----------------|------------|-------|-----------------|
| 12          | C012       | John       | Doe       | john.doe@gmail.com | 9876543210 | Mumbai | 2023-11-15      |
