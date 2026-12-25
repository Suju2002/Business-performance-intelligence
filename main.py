import sqlite3
import pandas as pd
import os

# Create processed data folder
os.makedirs("data/processed", exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect("data/processed/business_intelligence.db")

# Load CSV files
orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
customers = pd.read_csv("data/raw/olist_customers_dataset.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")
products = pd.read_csv("data/raw/olist_products_dataset.csv")
categories = pd.read_csv("data/raw/product_category_name_translation.csv")

# Load data into SQLite tables
orders.to_sql("orders", conn, if_exists="replace", index=False)
customers.to_sql("customers", conn, if_exists="replace", index=False)
items.to_sql("order_items", conn, if_exists="replace", index=False)
products.to_sql("products", conn, if_exists="replace", index=False)
categories.to_sql("categories", conn, if_exists="replace", index=False)

print("All five CSV files successfully loaded into SQLite!")

# Close database connection
conn.close()