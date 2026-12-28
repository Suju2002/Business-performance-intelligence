
import pandas as pd
from pathlib import Path

DATA_FILE = Path(
    "data/processed/cleaned/olist_orders_dataset.csv"
)

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "Cleaned orders dataset not found. "
        "Run python/data_cleaning.py first."
    )

orders = pd.read_csv(DATA_FILE)

print("=" * 55)
print("EXPLORATORY DATA ANALYSIS")
print("=" * 55)

print("\nDataset shape:", orders.shape)

print("\nColumn names:")
print(orders.columns.tolist())

print("\nOrder status counts:")
print(orders["order_status"].value_counts())

print("\nMissing values:")
print(orders.isnull().sum())

print("\nEDA COMPLETED")
