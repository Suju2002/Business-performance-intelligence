
import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
CLEANED_DIR = Path("data/processed/cleaned")
DATABASE_DIR = Path("data/processed")
DATABASE_PATH = DATABASE_DIR / "business_intelligence.db"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

# Define datasets and their SQLite table names
datasets = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "categories": "product_category_name_translation.csv"
}

# Check that all cleaned files exist
for table_name, filename in datasets.items():
    file_path = CLEANED_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {file_path}. "
            "Run python/data_cleaning.py first."
        )

print("=" * 60)
print("BUSINESS INTELLIGENCE DATABASE PIPELINE")
print("=" * 60)

# Load all datasets before opening the database
dataframes = {}

for table_name, filename in datasets.items():
    file_path = CLEANED_DIR / filename
    dataframes[table_name] = pd.read_csv(file_path)

    print(
        f"Loaded {table_name}: "
        f"{len(dataframes[table_name])} rows"
    )

# Write all tables in one transaction
conn = sqlite3.connect(DATABASE_PATH)

try:
    with conn:
        for table_name, df in dataframes.items():
            df.to_sql(
                table_name,
                conn,
                if_exists="replace",
                index=False
            )

    print("\nAll five cleaned datasets loaded successfully!")

except Exception:
    print("\nDatabase loading failed.")
    raise

finally:
    conn.close()

print(f"\nDatabase location: {DATABASE_PATH}")
print("=" * 60)
