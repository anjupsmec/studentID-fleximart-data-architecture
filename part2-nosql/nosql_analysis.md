# NoSQL Justification Report

## Section A: Limitations of RDBMS (150 words)

Current relational databases like MySQL have several limitations for FlexiMart’s product catalog:

1. **Different Attributes Across Products:** In an RDBMS, every column in a table must be predefined. Products like laptops (RAM, processor) and shoes (size, color) require separate tables or many nullable columns, leading to sparse or complex schemas.

2. **Frequent Schema Changes:** Adding new product types often requires altering table structures, which is time-consuming and may cause downtime.

3. **Nested Data (Customer Reviews):** Storing reviews in separate tables requires joins, making queries complex and slower for analytics or fetching products with embedded reviews.

Overall, relational schemas are rigid and struggle to efficiently represent diverse, evolving product catalogs with embedded and hierarchical data.

---

## Section B: NoSQL Benefits (150 words)

MongoDB addresses these limitations effectively:

1. **Flexible Schema:** Each product document can have its own set of attributes, eliminating the need for fixed columns.

2. **Embedded Documents:** Reviews can be stored within product documents as arrays, allowing fast retrieval without complex joins.

3. **Horizontal Scalability:** MongoDB supports sharding, distributing data across multiple servers, enabling handling of large and growing product catalogs efficiently.

4. **Rapid Schema Evolution:** New product types can be added without altering existing documents or database structures, reducing downtime.

These features make MongoDB highly suitable for FlexiMart’s diverse and dynamic catalog, simplifying data modeling and improving read/write performance.

---

## Section C: Trade-offs (100 words)

While MongoDB offers flexibility, there are trade-offs:

1. **Consistency:** MongoDB sacrifices strict ACID transactions (in some scenarios), which can affect consistency compared to relational databases.

2. **Complex Queries:** Aggregations and joins across multiple collections are less straightforward, making some analytics or reporting tasks harder than in SQL.

Despite these trade-offs, MongoDB’s advantages for flexible schema and embedded data make it ideal for FlexiMart’s product catalog expansion.
