# Business Performance & Revenue Intelligence

An end-to-end business analytics project analysing e-commerce revenue, product category performance, delivery efficiency, and customer behaviour using the **Olist Brazilian E-Commerce Public Dataset (2016–2018)**.

The project uses Python, SQL, SQLite, and data visualisations to transform raw transaction data into business insights and actionable recommendations. Power BI dashboard development is planned.

## 1. Project Overview

E-commerce businesses need more than sales figures to understand their performance. Revenue growth, product category contribution, delivery efficiency, customer retention, and customer satisfaction all influence business outcomes.

This project analyses approximately 100,000 historical orders to:

- Evaluate revenue and order performance.
- Identify high-performing product categories.
- Measure delivery efficiency.
- Understand customer purchasing behaviour.
- Evaluate customer satisfaction.
- Develop data-driven business recommendations.

## 2. Dashboard Preview

![Business Performance Dashboard](reports/dashboard_screenshot.png)

**Dashboard highlights:**
- Delivered orders and merchandise revenue.
- Average order value.
- Monthly revenue trends.
- Top 10 product categories by revenue.

## 3. Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Exploratory visualisation |
| SQL | Business queries and KPI calculations |
| SQLite | Analytical database |
| Power BI | Dashboard development planned; preview image included |
| Git & GitHub | Version control and project management |

## 4. Dataset

**Source:** [Olist Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains approximately 100,000 orders and related information covering customers, orders, payments, products, sellers, reviews, and delivery.

**Analysis period:** 2016–2018.

The analysis uses multiple related datasets to evaluate business performance across revenue, operations, and customer metrics.

## 5. Key Business Metrics

| KPI | Result |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 |
| Delivered merchandise revenue | R$13.22M |
| Average order value | R$137.04 |
| Average delivery time | 12.56 days |
| On-time delivery rate | 91.89% |
| Repeat customer rate | 3.00% |
| Average review score | 4.09 / 5 |

*Revenue represents delivered merchandise value, excluding freight. AOV is calculated using delivered merchandise revenue divided by delivered orders. Operational and customer metrics use their respective valid subsets.*

## 6. Key Business Findings

### Revenue and product categories
- Health & Beauty was the highest-revenue product category.
- Watches & Gifts and Bed, Bath & Table were other major revenue contributors.
- Revenue trends show substantial monthly variation across the analysis period.

### Delivery performance
- The on-time delivery rate was 91.89%.
- An average delivery time of 12.56 days provides a baseline for evaluating operational efficiency.
- Late deliveries represent an opportunity for further investigation.

### Customer behaviour
- The repeat customer rate was 3.00%.
- This indicates that repeat purchasing is an important area for further investigation.
- The average review score was 4.09 out of 5.

## 7. Business Recommendations

| Business area | Recommendation |
|---|---|
| Delivery operations | Investigate delayed orders and identify operational bottlenecks. |
| Customer retention | Develop customer engagement and repeat-purchase strategies. |
| Category management | Monitor high-revenue categories and evaluate their performance over time. |
| Customer experience | Investigate low review scores and recurring service issues. |
| Performance monitoring | Track revenue, delivery, and customer KPIs through future dashboard development. |

These recommendations are analytical opportunities, not proven causal outcomes.

## 8. Project Architecture

The project follows a data processing and analysis workflow:

```text
Raw Olist Dataset
       |
       v
Data Cleaning & Validation
       |
       v
Python / Pandas Processing
       |
       v
SQLite Analytical Database
       |
       v
SQL Queries & KPI Analysis
       |
       v
Processed Analytical Data
       |
       v
Power BI Dashboard & Reports
       |
       v
Business Insights & Recommendations
```

## 9. Project Structure

```text
business-performance-intelligence/
│
├── data/
│   ├── raw/                     # Original datasets (not committed)
│   └── processed/               # Processed CSVs and database
│
├── python/
│   ├── data_cleaning.py
│   ├── data_quality.py
│   ├── exploratory_analysis.py
│   ├── kpi_analysis.py
│   ├── review_validation.py
│   └── visualization.py
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── reports/
│   ├── dashboard_screenshot.png
│   ├── monthly_revenue.png
│   └── top_categories.png
│
├── docs/
│   └── business_insights.md
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 10. How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/Suju2002/Business-performance-intelligence.git
cd Business-performance-intelligence
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the dataset

Download the Olist dataset from Kaggle and extract the CSV files into:

```text
data/raw/
```

### Step 5: Run the analysis

```bash
python main.py
python python/kpi_analysis.py
python python/visualization.py
```

A dashboard preview image is included in `reports/dashboard_screenshot.png`. The Power BI `.pbix` project file is not currently included in this repository.

*Note: The original dataset is not included in this repository. Some scripts may require the dataset and processed files to be generated first.*

## 11. Project Limitations

- Product cost information is unavailable; therefore, net profit and gross margin cannot be calculated.
- Marketing expenditure is unavailable, so marketing ROI cannot be measured.
- The dataset represents historical activity from 2016–2018.
- Some product categories have missing category mappings.
- The analysis is descriptive and does not establish causation.
- Customer retention analysis is limited to the purchasing history available in the dataset.

## 12. Future Improvements

- Develop predictive delivery-delay indicators.
- Introduce customer segmentation and retention analysis.
- Expand regional and seller performance analysis.
- Automate recurring KPI reporting.
- Explore forecasting models for revenue trends.

## 13. Dataset Attribution

This project uses the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), made available through Kaggle.

Dataset licence: **CC BY-NC-SA 4.0**. Review the licence before redistributing or commercially using the dataset or derivative materials.

---

**Author:** Sujan P  
**GitHub:** [@Suju2002](https://github.com/Suju2002)  
**Repository:** [Business Performance & Revenue Intelligence](https://github.com/Suju2002/Business-performance-intelligence)
