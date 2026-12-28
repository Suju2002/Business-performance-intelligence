
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. LOAD DATA
# --------------------------------------------------

DATA_DIR = Path("data/processed/cleaned")
OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")
items = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv")
payments = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")
products = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")
translation = pd.read_csv(
    DATA_DIR / "product_category_name_translation.csv"
)
customers = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")

# Convert date columns
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)
orders["order_delivered_customer_date"] = pd.to_datetime(
    orders["order_delivered_customer_date"]
)
orders["order_estimated_delivery_date"] = pd.to_datetime(
    orders["order_estimated_delivery_date"]
)

# --------------------------------------------------
# 2. OVERALL SALES AND PAYMENT ANALYSIS
# --------------------------------------------------

print("\nOVERALL SALES")

print("Total item sales:", round(items["price"].sum(), 2))
print("Total freight:", round(items["freight_value"].sum(), 2))
print("Total payment value:", round(payments["payment_value"].sum(), 2))

print("\nPAYMENT TYPES")
print(payments["payment_type"].value_counts())

# --------------------------------------------------
# 3. DELIVERED BUSINESS KPIs
# --------------------------------------------------

delivered = orders[
    orders["order_status"] == "delivered"
].copy()

delivered_items = items[
    items["order_id"].isin(delivered["order_id"])
].copy()

revenue = delivered_items["price"].sum()
delivered_order_count = delivered["order_id"].nunique()
aov = revenue / delivered_order_count

print("\nBUSINESS KPIs")
print("Delivered orders:", delivered_order_count)
print("Delivered merchandise revenue:", round(revenue, 2))
print("Average order value:", round(aov, 2))

# --------------------------------------------------
# 4. MONTHLY REVENUE ANALYSIS
# --------------------------------------------------

monthly = delivered[
    ["order_id", "order_purchase_timestamp"]
].merge(
    items[["order_id", "price"]],
    on="order_id",
    how="inner"
)

monthly["month"] = (
    monthly["order_purchase_timestamp"].dt.to_period("M").astype(str)
)

monthly_revenue = (
    monthly.groupby("month")["price"]
    .sum()
    .reset_index()
)

monthly_revenue["price"] = monthly_revenue["price"].round(2)

print("\nMONTHLY REVENUE")
print(monthly_revenue.to_string(index=False))

monthly_revenue.to_csv(
    OUTPUT_DIR / "monthly_revenue.csv",
    index=False
)

# --------------------------------------------------
# 5. PRODUCT CATEGORY PERFORMANCE
#    DELIVERED ORDERS ONLY
# --------------------------------------------------

category_data = (
    delivered_items
    .merge(
        products[["product_id", "product_category_name"]],
        on="product_id",
        how="left"
    )
    .merge(
        translation,
        on="product_category_name",
        how="left"
    )
)

category_data["category"] = (
    category_data["product_category_name_english"]
    .fillna(category_data["product_category_name"])
    .fillna("Unknown")
)

category_revenue = (
    category_data.groupby("category")
    .agg(
        revenue=("price", "sum"),
        total_orders=("order_id", "nunique")
    )
    .reset_index()
)

category_revenue["average_order_value"] = (
    category_revenue["revenue"] / category_revenue["total_orders"]
)

category_revenue = category_revenue.sort_values(
    "revenue", ascending=False
)

for column in ["revenue", "average_order_value"]:
    category_revenue[column] = category_revenue[column].round(2)

print("\nTOP 10 PRODUCT CATEGORIES - DELIVERED ORDERS")
print(category_revenue.head(10).to_string(index=False))

category_revenue.to_csv(
    OUTPUT_DIR / "category_revenue.csv",
    index=False
)

# --------------------------------------------------
# 6. DELIVERY PERFORMANCE
# --------------------------------------------------

valid_deliveries = delivered[
    delivered["order_delivered_customer_date"].notna()
    & delivered["order_estimated_delivery_date"].notna()
].copy()

valid_deliveries["delivery_days"] = (
    valid_deliveries["order_delivered_customer_date"]
    - valid_deliveries["order_purchase_timestamp"]
).dt.total_seconds() / 86400

valid_deliveries["is_late"] = (
    valid_deliveries["order_delivered_customer_date"]
    > valid_deliveries["order_estimated_delivery_date"]
)

on_time_rate = (~valid_deliveries["is_late"]).mean() * 100

print("\nDELIVERY PERFORMANCE")
print(
    "Average delivery time (days):",
    round(valid_deliveries["delivery_days"].mean(), 2)
)
print("Late deliveries:", int(valid_deliveries["is_late"].sum()))
print("On-time delivery rate (%):", round(on_time_rate, 2))

# --------------------------------------------------
# 7. CUSTOMER BEHAVIOUR
# --------------------------------------------------

customer_orders = delivered[
    ["order_id", "customer_id"]
].merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left"
)

customer_order_counts = (
    customer_orders.groupby("customer_unique_id")["order_id"]
    .nunique()
)

repeat_customers = int((customer_order_counts > 1).sum())
one_time_customers = int((customer_order_counts == 1).sum())
total_customers = len(customer_order_counts)

print("\nCUSTOMER BEHAVIOUR")
print("Total unique customers:", total_customers)
print("One-time customers:", one_time_customers)
print("Repeat customers:", repeat_customers)
print(
    "Repeat customer rate (%):",
    round(repeat_customers / total_customers * 100, 2)
)

# --------------------------------------------------
# 8. CUSTOMER SATISFACTION
# --------------------------------------------------

print("\nCUSTOMER SATISFACTION")
print("Average review score:", round(reviews["review_score"].mean(), 2))

print("\nREVIEW SCORE DISTRIBUTION")
print(reviews["review_score"].value_counts().sort_index())

positive_reviews = (reviews["review_score"] >= 4).sum()
total_reviews = reviews["review_score"].count()

print(
    "Positive review percentage (%):",
    round(positive_reviews / total_reviews * 100, 2)
)

# --------------------------------------------------
# 9. EXPORT SUMMARY
# --------------------------------------------------

print("\nANALYSIS COMPLETE")
print("Processed files saved in:", OUTPUT_DIR)
print("- monthly_revenue.csv")
print("- category_revenue.csv")
