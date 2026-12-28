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
Data Quality Audit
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
Visualisations & Dashboard Development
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
│   └── processed/               # Cleaned datasets and database (not committed)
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
│   ├── data_cleaning_summary.csv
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

Download the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle.

Extract all original CSV files into:

```text
data/raw/
```

The original datasets are not included in this repository.

### Step 5: Run the data quality audit

```bash
python python/data_quality.py
```

This examines dataset dimensions, missing values, exact duplicate rows and repeated identifier values.

### Step 6: Run data cleaning

```bash
python python/data_cleaning.py
```

This standardises column names, removes exact duplicate rows, converts invalid zero product weights into missing values and saves cleaned datasets in:

```text
data/processed/cleaned/
```

A cleaning summary is generated at:

```text
reports/data_cleaning_summary.csv
```

### Step 7: Perform exploratory data analysis

```bash
python python/exploratory_analysis.py
```

This examines the cleaned orders dataset, including its structure, order statuses and missing values.

### Step 8: Build the SQLite database

```bash
python main.py
```

This loads five cleaned datasets (orders, customers, order items, products and category translations) into the SQLite analytical database:

```text
data/processed/business_intelligence.db
```

### Step 9: Run business KPI analysis

```bash
python python/kpi_analysis.py
```

This calculates revenue, payment, delivery, customer behaviour and customer