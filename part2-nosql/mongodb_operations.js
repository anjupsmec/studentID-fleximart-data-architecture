/**
 * mongodb_operations.js
 * Task 2.2 - MongoDB Implementation for FlexiMart
 */

const { MongoClient } = require("mongodb");
const fs = require("fs");

// Connection URI - change if needed
const uri = "mongodb://localhost:27017";
const client = new MongoClient(uri);

async function run() {
  try {
    await client.connect();
    const db = client.db("fleximart");
    const products = db.collection("products");

    /**
     * Operation 1: Load Data
     * Import products_catalog.json into 'products' collection
     */
    const data = JSON.parse(fs.readFileSync("data/products_catalog.json", "utf-8"));
    await products.deleteMany({}); // Clean collection before inserting
    await products.insertMany(data);
    console.log("Operation 1: Data loaded successfully.");

    /**
     * Operation 2: Basic Query
     * Find all Electronics products with price < 50000
     * Return only: name, price, stock
     */
    const electronics = await products
      .find({ category: "Electronics", price: { $lt: 50000 } })
      .project({ _id: 0, name: 1, price: 1, stock: 1 })
      .toArray();
    console.log("Operation 2: Electronics < 50000");
    console.table(electronics);

    /**
     * Operation 3: Review Analysis
     * Find products with average rating >= 4.0
     */
    const topRated = await products
      .aggregate([
        { $unwind: "$reviews" },
        {
          $group: {
            _id: "$product_id",
            name: { $first: "$name" },
            avgRating: { $avg: "$reviews.rating" },
          },
        },
        { $match: { avgRating: { $gte: 4.0 } } },
        { $project: { _id: 0, product_id: "$_id", name: 1, avgRating: 1 } },
      ])
      .toArray();
    console.log("Operation 3: Products with avg rating >= 4.0");
    console.table(topRated);

    /**
     * Operation 4: Update Operation
     * Add a new review to product ELEC001
     */
    const newReview = {
      user: "U999",
      rating: 4,
      comment: "Good value",
      date: new Date(),
    };
    await products.updateOne(
      { product_id: "ELEC001" },
      { $push: { reviews: newReview } }
    );
    console.log("Operation 4: New review added to ELEC001.");

    /**
     * Operation 5: Complex Aggregation
     * Calculate average price by category
     * Return: category, avg_price, product_count
     * Sort by avg_price descending
     */
    const avgPriceByCategory = await products
      .aggregate([
        {
          $group: {
            _id: "$category",
            avg_price: { $avg: "$price" },
            product_count: { $sum: 1 },
          },
        },
        { $project: { _id: 0, category: "$_id", avg_price: 1, product_count: 1 } },
        { $sort: { avg_price: -1 } },
      ])
      .toArray();
    console.log("Operation 5: Average price by category");
    console.table(avgPriceByCategory);

  } catch (err) {
    console.error(err);
  } finally {
    await client.close();
  }
}

run();
