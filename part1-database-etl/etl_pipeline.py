import sqlite3
import pandas as pd
from pathlib import Path

DB_NAME = "fleximart.db"
# Data folder is **outside** part1-database-etl
DATA_DIR = Path("data")
REPORT_FILE = Path("data_quality_report.txt")


# -------------------- HELPERS --------------------

def normalize_phone(phone):
    if pd.isna(phone):
        return None
    phone = str(phone).replace("+91", "").replace("-", "").strip()
    if phone.startswith("0"):
        phone = phone[1:]
    return phone


def normalize_date(date_val):
    if pd.isna(date_val):
        return None
    try:
        return pd.to_datetime(date_val, errors="coerce")
    except Exception:
        return None


def generate_quality_report(df, table_name):
    """
    Generates basic quality checks and appends to the report file
    """
    with open(REPORT_FILE, "a") as f:
        f.write(f"--- {table_name} Data Quality Report ---\n")
        f.write(f"Total records: {len(df)}\n")
        f.write(f"Missing values per column:\n{df.isna().sum()}\n")
        f.write(f"Duplicate records (based on primary key if any): {df.duplicated().sum()}\n\n")


# -------------------- ETL STEPS --------------------

def load_customers(conn):
    df = pd.read_csv(DATA_DIR / "customers_raw.csv")

    # Deduplicate
    df = df.drop_duplicates(subset=["customer_id"])

    # Clean fields
    df["email"] = df["email"].fillna("unknown@email.com")
    df["phone"] = df["phone"].apply(normalize_phone)
    df["city"] = df["city"].str.title().str.strip()
    df["registration_date"] = df["registration_date"].apply(normalize_date)

    # Drop table if exists
    conn.execute("DROP TABLE IF EXISTS customers")
    df.to_sql("customers", conn, if_exists="replace", index=False)
    print("Customers loaded:", len(df))

    # Generate quality report
    generate_quality_report(df, "Customers")


def load_products(conn):
    df = pd.read_csv(DATA_DIR / "products_raw.csv")

    # Clean fields
    df["product_name"] = df["product_name"].str.strip()
    df["category"] = df["category"].str.title().str.strip()
    df["price"] = df["price"].fillna(0).astype(float)
    df["stock_quantity"] = df["stock_quantity"].fillna(0).astype(int)

    # Drop table if exists
    conn.execute("DROP TABLE IF EXISTS products")
    df.to_sql("products", conn, if_exists="replace", index=False)
    print("Products loaded:", len(df))

    # Generate quality report
    generate_quality_report(df, "Products")


def load_sales(conn):
    df = pd.read_csv(DATA_DIR / "sales_raw.csv")

    # Deduplicate transactions
    df = df.drop_duplicates(subset=["transaction_id"])

    # Drop invalid rows
    df = df.dropna(subset=["customer_id", "product_id"])

    # Parse dates
    df["transaction_date"] = df["transaction_date"].apply(normalize_date)

    # Calculate subtotal
    df["subtotal"] = df["quantity"] * df["unit_price"]

    # -------- ORDER ITEMS --------
    order_items = df[[
        "transaction_id",
        "product_id",
        "quantity",
        "unit_price",
        "subtotal"
    ]].rename(columns={
        "transaction_id": "order_id"
    })

    # Drop table if exists
    conn.execute("DROP TABLE IF EXISTS order_items")
    order_items.to_sql("order_items", conn, if_exists="replace", index=False)

    # -------- ORDERS --------
    orders = df.groupby(
        ["transaction_id", "customer_id", "transaction_date", "status"],
        as_index=False
    )["subtotal"].sum()

    orders = orders.rename(columns={
        "transaction_id": "order_id",
        "transaction_date": "order_date",
        "subtotal": "total_amount"
    })

    # Drop table if exists
    conn.execute("DROP TABLE IF EXISTS orders")
    orders.to_sql("orders", conn, if_exists="replace", index=False)

    print("Orders loaded:", len(orders))
    print("Order items loaded:", len(order_items))

    # Generate quality report
    generate_quality_report(orders, "Orders")
    generate_quality_report(order_items, "Order Items")


# -------------------- MAIN --------------------

def run_etl():
    # Clear existing report
    if REPORT_FILE.exists():
        REPORT_FILE.unlink()

    conn = sqlite3.connect(DB_NAME)

    load_customers(conn)
    load_products(conn)
    load_sales(conn)

    conn.close()
    print("ETL pipeline completed successfully. Data quality report generated.")


if __name__ == "__main__":
    run_etl()
