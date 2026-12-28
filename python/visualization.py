
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Project directories
OUTPUT_DIR = Path("reports")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Chart styling
sns.set_theme(style="whitegrid")

# Load processed revenue data
monthly = pd.read_csv("data/processed/monthly_revenue.csv")
categories = pd.read_csv("data/processed/category_revenue.csv")

# ------------------------------------------
# 1. MONTHLY REVENUE TREND
# ------------------------------------------

plt.figure(figsize=(12, 5))

plt.plot(
    monthly["month"],
    monthly["price"],
    marker="o"
)

plt.title("Monthly Delivered Merchandise Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (R$)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

# ------------------------------------------
# 2. TOP 10 PRODUCT CATEGORIES
# ------------------------------------------

top_categories = categories.nlargest(10, "revenue").copy()

top_categories["category"] = (
    top_categories["category"]
    .str.replace("_", " ", regex=False)
    .str.title()
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=top_categories,
    x="revenue",
    y="category"
)

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue (R$)")
plt.ylabel("Product Category")
plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_categories.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Charts saved successfully in the reports folder!")
