
import pandas as pd

reviews = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")

print("=" * 55)
print("REVIEW DUPLICATE VALIDATION")
print("=" * 55)

# 1. Repeated review IDs
duplicate_ids = reviews[
    reviews.duplicated(subset="review_id", keep=False)
].sort_values("review_id")

print("\n1. Repeated review IDs")
print("Rows involved:", len(duplicate_ids))
print("Unique repeated IDs:", duplicate_ids["review_id"].nunique())

# 2. Exact duplicate records
exact_duplicates = reviews.duplicated().sum()

print("\n2. Exact duplicate rows")
print("Count:", exact_duplicates)

# 3. Multiple reviews per order
multiple_reviews = reviews[
    reviews.duplicated(subset="order_id", keep=False)
].sort_values("order_id")

print("\n3. Orders with multiple review records")
print("Rows involved:", len(multiple_reviews))
print("Unique orders:", multiple_reviews["order_id"].nunique())

# 4. Show examples of repeated review IDs
print("\n4. Sample repeated review IDs")
if not duplicate_ids.empty:
    print(duplicate_ids.head(10).to_string(index=False))
else:
    print("No repeated review IDs found.")

print("\n" + "=" * 55)
print("VALIDATION COMPLETED")
print("=" * 55)
