# FlexiMart Database Schema Documentation

## Entity-Relationship Description

### ENTITY: customers
**Purpose:** Stores customer information for the e-commerce platform.

**Attributes:**
- `customer_id` (PK): Unique identifier for each customer.
- `first_name`: Customer's first name.
- `last_name`: Customer's last name.
- `email`: Customer's email address.
- `phone`: Contact number of the customer.
- `city`: Customer's city of residence.
- `registration_date`: Date when the customer registered.

**Relationships:**
- One customer can place **many orders** (1:M relationship with `orders` table).

---

### ENTITY: products
**Purpose:** Stores information about all products available in the store.

**Attributes:**
- `product_id` (PK): Unique identifier for each product.
- `product_name`: Name of the product.
- `category`: Product category (Electronics, Fashion, Groceries, etc.).
- `price`: Price of the product.
- `stock_quantity`: Number of items available in stock.

**Relationships:**
- One product can appear in **many order items** (1:M relationship with `order_items` table).

---

### ENTITY: orders
**Purpose:** Stores each order placed by a customer.

**Attributes:**
- `order_id` (PK): Unique identifier for each order.
- `customer_id` (FK): References `customers.customer_id`.
- `order_date`: Date of order placement.
- `status`: Current status of the order (Completed, Pending, Cancelled).
- `total_amount`: Total amount of the order (sum of subtotals from `order_items`).

**Relationships:**
- One order can contain **many order items** (1:M relationship with `order_items` table).

---

### ENTITY: order_items
**Purpose:** Stores the details of products in each order.

**Attributes:**
- `order_item_id` (PK): Unique identifier for each order item.
- `order_id` (FK): References `orders.order_id`.
- `product_id` (FK): References `products.product_id`.
- `quantity`: Number of units ordered for the product.
- `unit_price`: Price of a single unit at the time of order.
- `subtotal`: Calculated as `quantity × unit_price`.

**Relationships:**
- Each `order_item` belongs to **one order** and **one product** (M:1 with both `orders` and `products`).

---

## Normalization Explanation (3NF)

The database schema is designed to comply with **Third Normal Form (3NF)**:

1. **Functional Dependencies:**
   - `customer_id → first_name, last_name, email, phone, city, registration_date`
   - `product_id → product_name, category, price, stock_quantity`
   - `order_id → customer_id, order_date, status, total_amount`
   - `order_item_id → order_id, product_id, quantity, unit_price, subtotal`

2. **Avoiding Redundancy:**
   - Customers’ information is stored **once** in `customers`, avoiding repetition across orders.
   - Product details are centralized in `products` to prevent storing names, categories, or prices repeatedly in orders.
   - `order_items` links products to orders without duplicating customer or product information.

3. **Avoiding Anomalies:**
   - **Update Anomaly:** Updating a product price requires change only in `products`, not across all past order items.
   - **Insert Anomaly:** New products can be added to `products` without needing an order.
   - **Delete Anomaly:** Deleting an order removes related `order_items` but keeps customer and product data intact.

4. **Justification for 3NF:**
   - All tables have a **primary key** and all non-key attributes are **fully functionally dependent** on the key.
   - No table contains **transitive dependencies**, e.g., `customer_name` is not stored in `orders` because `customer_id` already references `customers`.
   - This design ensures minimal redundancy, easy maintenance, and data integrity.

---

## Sample Data Representation

### Customers
| customer_id | first_name | last_name | email                  | phone       | city      | registration_date |
|-------------|------------|-----------|------------------------|------------|-----------|-----------------|
| C001        | Rahul      | Sharma    | rahul.sharma@gmail.com | 9876543210 | Bangalore | 2023-01-15      |
| C002        | Priya      | Patel     | priya.patel@yahoo.com  | 9988776655 | Mumbai    | 2023-02-20      |
| C003        | Amit       | Kumar     | unknown@email.com      | 9765432109 | Delhi     | 2023-03-10      |

### Products
| product_id | product_name           | category    | price   | stock_quantity |
|------------|-----------------------|------------|--------|----------------|
| P001       | Samsung Galaxy S21    | Electronics| 45999  | 150            |
| P002       | Nike Running Shoes    | Fashion    | 3499   | 80             |
| P003       | Apple MacBook Pro     | Electronics| 0      | 45             |

### Orders
| order_id | customer_id | order_date | status     | total_amount |
|----------|------------|------------|------------|--------------|
| O001     | C001       | 2024-01-15 | Completed  | 45999        |
| O002     | C002       | 2024-01-16 | Completed  | 5998         |
| O003     | C003       | 2024-01-22 | Completed  | 52999        |

### Order Items
| order_item_id | order_id | product_id | quantity | unit_price | subtotal |
|---------------|----------|------------|---------|-----------|---------|
| OI001         | O001     | P001       | 1       | 45999     | 45999   |
| OI002         | O002     | P004       | 2       | 2999      | 5998    |
| OI003         | O003     | P007       | 1       | 52999     | 52999   |
