import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# Load processed revenue data
monthly = pd.read_csv("data/processed/monthly_revenue.csv")
categories = pd.read_csv("data/processed/category_revenue.csv")

# 1. Monthly Revenue Trend
plt.figure(figsize=(12, 5))
plt.plot(monthly["month"], monthly["price"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_revenue.png")
plt.show()

# 2. Top 10 Product Categories
top_categories = categories.head(10)

plt.figure(figsize=(10, 6))
sns.barplot(data=top_categories, x="price", y="product_category_name_english")
plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("reports/top_categories.png")
plt.show()

print("Charts saved successfully in the reports folder!")