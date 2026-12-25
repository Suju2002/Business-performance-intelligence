import pandas as pd

orders = pd.read_csv("data/raw/olist_orders_dataset.csv")

print("Dataset shape:", orders.shape)

print("\nColumn names:")
print(orders.columns.tolist())

print("\nOrder status counts:")
print(orders["order_status"].value_counts())

print("\nMissing values:")
print(orders.isnull().sum())