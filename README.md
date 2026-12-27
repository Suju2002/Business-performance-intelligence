# Business Performance & Revenue Intelligence

An end-to-end business analytics project focused on **supply chain, e-commerce revenue, and operational performance**, using the Olist Brazilian E-Commerce Public Dataset.

## 1. Project Overview

E-commerce businesses need to understand more than just sales figures. Revenue trends, product category performance, delivery efficiency, customer retention, and customer satisfaction all influence business performance.

This project analyses real-world e-commerce transaction data to identify performance patterns, measure key business KPIs, and develop data-driven recommendations.

## Dashboard Preview

![Business Performance Dashboard](reports/dashboard_screenshot.png)

## 2. Business Objectives

- Analyse revenue trends and order performance.
- Identify the highest-performing product categories.
- Measure average order value (AOV).
- Evaluate delivery performance and late deliveries.
- Understand customer purchasing and repeat-order behaviour.
- Analyse customer satisfaction through review scores.
- Generate actionable business recommendations.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and processing |
| Pandas & NumPy | Data manipulation |
| Matplotlib & Seaborn | Data visualization |
| SQL | Business queries and KPI analysis |
| SQLite | Structured data storage |
| Power BI | Planned interactive dashboard |

## 4. Dataset

**Source:** [Olist Brazilian E-Commerce Public Dataset – Kaggle](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

The dataset contains approximately 100,000 orders and multiple related datasets covering customers, orders, payments, products, sellers, reviews, and delivery information.

The analysis uses the available data from 2016–2018.

## 5. Key Business Metrics

| KPI | Result |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 |
| Delivered merchandise revenue | R$13.22 million |
| Average order value (delivered) | R$137.04 |
| Average delivery time | 12.56 days |
| On-time delivery rate | 91.89% |
| Repeat customer rate | 3.00% |
| Average review score | 4.09 / 5 |

*Revenue figures represent merchandise value, not net profit. Delivery and customer metrics use their respective valid subsets of the dataset.*

## 6. Key Findings

- Health & Beauty generated the highest delivered merchandise revenue among product categories.
- Watches & Gifts and Bed, Bath & Table were also major revenue contributors.
- The on-time delivery rate was 91.89%, indicating an opportunity to investigate delayed deliveries.
- The repeat customer rate was 3%, suggesting an opportunity to improve customer retention.
- The average review score was 4.09 out of 5, providing a useful overall satisfaction indicator.

## 7. Business Recommendations

1. **Delivery optimization:** Investigate delayed deliveries and identify operational bottlenecks.
2. **Customer retention:** Develop customer engagement and repeat-purchase strategies.
3. **Category management:** Monitor high-revenue categories and evaluate their order trends.
4. **Customer experience:** Analyse low review scores to identify service and delivery issues.
5. **Performance monitoring:** Track revenue, delivery, and customer KPIs through an interactive dashboard.

## 8. Project Structure

```text
business-performance-intelligence/
│
├── data/
│   ├── raw/                 # Original datasets (not committed)
│   └── processed/           # Processed analytical datasets
│
├── python/
│   ├── data_cleaning.py
│   ├── exploratory_analysis.py
│   ├── kpi_analysis.py
│   └── visualization.py
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── powerbi/                 # Dashboard development
├── reports/                 # Generated visualizations
├── docs/
│   └── business_insights.md
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 9. How to Run

### Clone the repository

```bash
git clone https://github.com/Suju2002/Business-performance-intelligence.git
cd Business-performance-intelligence
```

### Create and activate a virtual environment

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Add the dataset

Download the Olist dataset from Kaggle and extract its CSV files into:

```text
data/raw/
```

### Run the analysis

```bash
python main.py
python python/kpi_analysis.py
python python/visualization.py
```

## 10. Project Limitations

- The dataset does not contain product cost information, so net profit cannot be calculated.
- Marketing expenditure is unavailable, so marketing ROI cannot be measured.
- The dataset covers a historical period (2016–2018).
- Some product categories have missing category mappings.
- The analysis is descriptive and does not establish causation.

## 11. Future Improvements

- Develop an interactive Power BI dashboard.
- Add deeper regional and seller performance analysis.
- Build delivery delay risk indicators.
- Develop customer segmentation.
- Introduce automated KPI reporting.

## 12. Dataset Attribution

This project uses the Olist Brazilian E-Commerce Public Dataset, made available through Kaggle.

Dataset licence: **CC BY-NC-SA 4.0**. Please review the licence before redistributing or commercially using the dataset or derivative materials.

---

**Author:** Sujan P  
**GitHub:** [@Suju2002](https://github.com/Suju2002)