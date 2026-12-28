# Business Performance & Revenue Intelligence

An end-to-end business analytics project analysing e-commerce revenue, product category performance, delivery efficiency, and customer behaviour using the **Olist Brazilian E-Commerce Public Dataset (2016–2018)**.

The project uses Python, SQL, SQLite, and Power BI to transform raw transaction data into business insights and actionable recommendations.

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

**Power BI project file:** `powerbi/Business_Performance_Dashboard.pbix`

## 3. Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Exploratory visualisation |
| SQL | Business queries and KPI calculations |
| SQLite | Analytical database |
| Power BI | Interactive business performance dashboard |
| Git & GitHub | Version control and project management |

## 4. Dataset

**Source:** [Olist Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains approximately 100,000 orders and related information covering customers, orders, payments, products, sellers, reviews, and delivery.

**Analysis period:** 2016–2018.

The analysis uses multiple related datasets to evaluate business performance across revenue, operations, and customer metrics.

The original raw datasets are not included in this repository. Users must download them separately from Kaggle.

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
| Performance monitoring | Track revenue, delivery, and customer KPIs through dashboard reporting. |

These recommendations are analytical opportunities, not proven causal outcomes.

## 8. Project Architecture

The project follows a data processing and analysis workflow:

```text id="x4v6pu"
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
Power BI Dashboard & Visualisations
       |
       v
Business Insights & Recommendations
```

## 9. Project Structure

```text id="q8n4wy"
business-performance-intelligence/
│
├── data/
│   ├── raw/                         # Original datasets (not committed)
│   └── processed/
│       ├── cleaned/                 # Cleaned datasets (not committed)
│       ├── business_intelligence.db # SQLite database (not committed)
│       ├── category_revenue.csv     # Analytical output
│       └── monthly_revenue.csv      # Analytical output
│
├── docs/
│   └── business_insights.md
│
├── powerbi/
│   └── Business_Performance_Dashboard.pbix
│
├── python/
│   ├── data_cleaning.py
│   ├── data_quality.py
│   ├── exploratory_analysis.py
│   ├── kpi_analysis.py
│   ├── review_validation.py
│   └── visualization.py
│
├── reports/
│   ├── dashboard_screenshot.png
│   ├── data_cleaning_summary.csv
│   ├── monthly_revenue.png
│   └── top_categories.png
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 10. How to Run the Project

### Step 1: Clone the repository

```bash id="5z2dpl"
git clone https://github.com/Suju2002/Business-performance-intelligence.git
cd Business-performance-intelligence
```

### Step 2: Create a virtual environment

```bash id="8jcxq5"
python -m venv .venv
```

Activate on Windows:

```powershell id="5v6m9x"
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash id="k3q7vz"
pip install -r requirements.txt
```

### Step 4: Download the dataset

Download the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) from Kaggle.

Extract all original CSV files into:

```text id="f8n3yw"
data/raw/
```

The original datasets are not included in this repository.

### Step 5: Run the data quality audit

```bash id="7b2x9m"
python python/data_quality.py
```

This examines dataset dimensions, missing values, exact duplicate rows and repeated identifier values.

### Step 6: Run data cleaning

```bash id="c4p8zn"
python python/data_cleaning.py
```

This standardises column names, removes exact duplicate rows, converts invalid zero product weights into missing values and saves cleaned datasets in:

```text id="w6j2va"
data/processed/cleaned/
```

A cleaning summary is generated at:

```text id="t5k9rb"
reports/data_cleaning_summary.csv
```

### Step 7: Perform exploratory data analysis

```bash id="m2v7xc"
python python/exploratory_analysis.py
```

This examines the cleaned orders dataset, including its structure, order statuses and missing values.

### Step 8: Build the SQLite database

```bash id="n8z4qk"
python main.py
```

This loads five cleaned datasets (orders, customers, order items, products and category translations) into the SQLite analytical database:

```text id="r3y6pw"
data/processed/business_intelligence.db
```

### Step 9: Run business KPI analysis

```bash id="u7c4lm"
python python/kpi_analysis.py
```

This calculates revenue, payment, delivery, customer behaviour and customer satisfaction metrics. It also generates monthly revenue and product category performance datasets.

### Step 10: Run review validation

```bash id="v9x2ka"
python python/review_validation.py
```

This examines repeated review identifiers, exact duplicate records and orders associated with multiple reviews.

### Step 11: Generate visualisations

```bash id="h5q8ne"
python python/visualization.py
```

Generated visualisations are saved in the `reports/` directory.

### Step 12: Open the Power BI dashboard

Open the Power BI project file:

```text id="z6m3wd"
powerbi/Business_Performance_Dashboard.pbix
```

The dashboard presents delivered order performance, delivered revenue, average order value, monthly revenue trends and top product categories.

## 11. Project Limitations

- Product cost information is unavailable; therefore, net profit and gross margin cannot be calculated.
- Marketing expenditure is unavailable, so marketing ROI cannot be measured.
- The dataset represents historical activity from 2016–2018.
- Some product categories have missing category mappings.
- The analysis is descriptive and does not establish causation.
- Customer retention analysis is limited to the purchasing history available in the dataset.
- The Power BI dashboard uses pre-aggregated analytical datasets for its current visuals.

## 12. Future Improvements

- Develop predictive delivery-delay indicators.
- Introduce customer segmentation and retention analysis.
- Expand regional and seller performance analysis.
- Automate recurring KPI reporting.
- Explore forecasting models for revenue trends.
- Improve dashboard interactivity and data refresh automation.

## 13. Dataset Attribution

This project uses the [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), made available through Kaggle.

Dataset licence: **CC BY-NC-SA 4.0**. Review the licence before redistributing or commercially using the dataset or derivative materials.

---

**Author:** Sujan P

**GitHub:** [@Suju2002](https://github.com/Suju2002)

**Repository:** [Business Performance & Revenue Intelligence](https://github.com/Suju2002/Business-performance-intelligence)