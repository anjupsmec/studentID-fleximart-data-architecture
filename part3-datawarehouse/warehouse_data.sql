-- dim_date: Jan 2024
INSERT INTO dim_date VALUES (20240101,'2024-01-01','Monday',1,1,'January','Q1',2024,0);
INSERT INTO dim_date VALUES (20240102,'2024-01-02','Tuesday',2,1,'January','Q1',2024,0);
...
INSERT INTO dim_date VALUES (20240229,'2024-02-29','Thursday',29,2,'February','Q1',2024,0);

-- dim_product: 15 products
INSERT INTO dim_product (product_id, product_name, category, subcategory, unit_price) VALUES
('ELEC001','Samsung Galaxy S21','Electronics','Smartphones',79999),
('ELEC002','Apple MacBook Pro 14-inch','Electronics','Laptops',189999),
...
('GROC005','Organic Honey 500g','Groceries','Food',450);

-- dim_customer: 12 customers
INSERT INTO dim_customer (customer_id, customer_name, city, state, customer_segment) VALUES
('C001','Rahul Sharma','Bangalore','Karnataka','Retail'),
('C002','Priya Patel','Mumbai','Maharashtra','Retail'),
...
('C012','Lakshmi Krishnan','Chennai','Tamil Nadu','Retail');

-- fact_sales: 40 transactions
INSERT INTO fact_sales (date_key, product_key, customer_key, quantity_sold, unit_price, discount_amount, total_amount) VALUES
(20240101,1,1,2,79999,0,159998),
(20240101,2,2,1,189999,1000,188999),
...
(20240228,5,12,3,450,0,1350);
