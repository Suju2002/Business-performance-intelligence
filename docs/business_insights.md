# Business Performance & Revenue Intelligence

**An End-to-End Business Analytics Project | E-Commerce, Supply Chain & Logistics**

## 1. Project Overview

This project analyses the Olist Brazilian E-Commerce Public Dataset to evaluate business performance, revenue trends, product category performance, customer purchasing behaviour and delivery operations.

The objective is to transform raw transactional data into meaningful business insights using Python, SQL and data visualization techniques.

The project focuses on identifying revenue patterns, evaluating operational efficiency, understanding customer behaviour and developing data-driven business recommendations.

**Business Domain:** E-Commerce, Supply Chain & Logistics  
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, SQL, SQLite, Power BI  
**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Analysis Period:** 2016–2018

## 2. Dataset Overview

The analysis uses the Olist Brazilian E-Commerce Public Dataset, which contains approximately 100,000 orders and multiple related datasets.

The eight CSV files used in this project cover:

- Customers
- Orders
- Order items
- Order payments
- Order reviews
- Products
- Sellers
- Product category translations

### Order Statistics

| Metric | Value |
|---|---:|
| Total orders | 99,441 |
| Delivered orders | 96,478 |
| Cancelled orders | 625 |
| Unavailable orders | 609 |

Other order statuses include shipped, invoiced, processing, created and approved.

## 3. Revenue Analysis

Revenue analysis was performed using order item records, distinguishing between all order statuses and successfully delivered orders.

### Revenue KPIs

| Metric | Result |
|---|---:|
| Total merchandise revenue across all statuses | R$13,591,643.70 |
| Delivered-order merchandise revenue | R$13,221,498.11 |
| Delivered orders | 96,478 |
| Average merchandise revenue per delivered order | R$137.04 |
| Total freight charges across all item records | R$2,251,909.54 |

**Key observations:**

- Delivered orders account for the majority of merchandise revenue.
- Revenue calculations distinguish merchandise value from freight charges.
- Revenue across all order statuses is not equivalent to completed sales.

*Note: These figures represent merchandise revenue, not net profit. Freight is excluded from merchandise revenue.*

## 4. Product Category Performance

Product category analysis identifies which categories contribute the most to delivered merchandise revenue.

### Top 10 Categories by Revenue

| Category | Revenue (R$) |
|---|---:|
| Health & Beauty | 1,233,131.72 |
| Watches & Gifts | 1,166,176.98 |
| Bed, Bath & Table | 1,023,434.76 |
| Sports & Leisure | 954,852.55 |
| Computers & Accessories | 888,724.61 |
| Furniture & Decor | 711,927.69 |
| Housewares | 615,628.69 |
| Cool Stuff | 610,204.10 |
| Auto | 578,966.65 |
| Toys | 471,286.48 |

### Key Findings

- Health & Beauty generated the highest delivered merchandise revenue.
- Bed, Bath & Table recorded the highest order count among the top 10 categories, with 9,272 orders.
- Watches & Gifts generated strong revenue with an average order value of R$212.23.
- Computers & Accessories generated R$888,724.61 in delivered merchandise revenue.

These findings indicate that category performance varies depending on transaction volume and average transaction value.

## 5. Category-Level Average Order Value

Category-level AOV was calculated by dividing category revenue by the number of distinct delivered orders containing that category.

### Highest Category-Level AOV

| Category | Average Revenue per Order (R$) |
|---|---:|
| Computers | 1,235.50 |
| Small Appliances – Home Oven & Coffee | 647.08 |
| Home Appliances 2 | 475.57 |
| Agro Industry & Commerce | 398.68 |
| Kitchen Appliances & Food Preparation | 302.59 |

### Key Finding

Computers has the highest category-level average revenue per order, while Health & Beauty leads in total category revenue.

This demonstrates the difference between transaction value and overall sales volume.

*Note: Category-level AOV represents merchandise revenue per distinct order containing that category. An order containing multiple categories can contribute to the AOV of each category.*

## 6. Delivery Performance Analysis

Delivery performance was evaluated using delivered orders with valid delivery and estimated delivery timestamps.

| Metric | Result |
|---|---:|
| Average delivery time | 12.56 days |
| Late deliveries | 7,826 |
| On-time delivery rate | 91.89% |

### Key Findings

- The majority of eligible delivered orders arrived within the estimated delivery period.
- Late deliveries represent an opportunity to investigate logistics and fulfilment performance.
- Delivery performance should be monitored alongside revenue and customer satisfaction.

*Note: Delivery KPIs exclude records with missing or invalid timestamps.*

## 7. Customer Behaviour Analysis

Customer purchasing behaviour was analysed using unique customer identifiers.

| Metric | Result |
|---|---:|
| Unique customers | 93,358 |
| One-time customers | 90,557 |
| Repeat customers | 2,801 |
| Repeat customer rate | 3.00% |

### Key Findings

- Most customers in the dataset placed only one order.
- Repeat customers represent a relatively small share of unique customers.
- Customer retention and repeat-purchase strategies could be explored as business improvement opportunities.

*Note: Repeat customer rate is based on customers with more than one recorded order in the available dataset.*

## 8. Customer Satisfaction Analysis

Customer satisfaction was evaluated using the review score dataset.

| Metric | Result |
|---|---:|
| Average review score | 4.09 / 5 |
| Five-star reviews | 57,328 |
| Four-star reviews | 19,142 |
| Three-star reviews | 8,179 |
| Two-star reviews | 3,151 |
| One-star reviews | 11,424 |
| Positive reviews (4–5 stars) | 77.07% |

### Key Findings

- The average customer review score was 4.09 out of 5.
- Approximately 77.07% of review records had scores of four or five.
- Low review scores can be investigated alongside delivery delays and order fulfilment issues.

## 9. Payment Analysis

Payment records were examined to understand customer payment preferences.

| Payment Type | Number of Records |
|---|---:|
| Credit card | 76,795 |
| Boleto | 19,784 |
| Voucher | 5,775 |
| Debit card | 1,529 |
| Not defined | 3 |

### Key Finding

Credit cards account for the largest number of payment records in the dataset.

*Note: These figures represent payment records, not necessarily distinct orders or customers.*

## 10. Data Quality Audit

A data-quality audit was conducted across all eight CSV datasets.

### 10.1 Missing Values

**Orders dataset**

| Column | Missing Records |
|---|---:|
| Order approval timestamp | 160 |
| Carrier handover timestamp | 1,783 |
| Customer delivery timestamp | 2,965 |

**Products dataset**

| Column | Missing Records |
|---|---:|
| Product category | 610 |
| Product name length | 610 |
| Product description length | 610 |
| Product photos quantity | 610 |
| Product weight | 2 |
| Product length | 2 |
| Product height | 2 |
| Product width | 2 |

**Reviews dataset**

| Column | Missing Records | Percentage |
|---|---:|---:|
| Review comment title | 87,656 | 88.34% |
| Review comment message | 58,247 | 58.70% |

Missing review comments do not necessarily indicate invalid reviews because customers can submit scores without written feedback.

### 10.2 Duplicate Record Validation

The initial audit found:

- No exact duplicate complete rows in any of the eight datasets.
- No repeated order IDs in the orders dataset.
- Repeated IDs in order items and payments, which can occur naturally because an order may contain multiple items or payment records.

The order item identifier is meaningful within its order. Therefore, the combination of order ID and item ID should be considered when checking uniqueness.

### 10.3 Review Duplicate Validation

A separate validation was performed on the review dataset.

| Validation | Result |
|---|---:|
| Rows associated with repeated review IDs | 1,603 |
| Unique repeated review IDs | 789 |
| Exact duplicate rows | 0 |
| Rows belonging to orders with multiple review records | 1,098 |
| Orders with multiple review records | 547 |

Some repeated review IDs contained identical review scores, comments and timestamps but were associated with different order IDs.

**Data handling decision:**

- Original review records were preserved.
- Repeated review IDs were not automatically deleted.
- Review records must be aggregated carefully before joining with order-level or item-level datasets.
- The repeated review identifiers are documented as a data-quality limitation.

### 10.4 Category Mapping

Some products do not have category information or a corresponding English category mapping.

The analysis identified:

- Missing category revenue: R$170,726.63
- Affected orders: 1,392

These records were disclosed rather than assigned arbitrary categories.

### 10.5 Revenue Join Integrity

Order items and payment records can contain multiple records per order.

Joining both datasets directly at their original level can multiply rows and inflate revenue.

To prevent this:

- Order item revenue was calculated separately.
- Payment values were analysed separately.
- Aggregation was performed before combining information where required.

### 10.6 Overall Data Quality Assessment

The dataset is suitable for descriptive business intelligence analysis, provided that missing values, repeated identifiers, historical coverage and join-grain limitations are handled transparently.

Original raw datasets were preserved.

## 11. Business Recommendations

Based on the findings, the following recommendations are proposed:

1. **Revenue monitoring:** Track high-revenue product categories to understand their contribution to overall sales.
2. **Category growth:** Investigate high-AOV categories to identify opportunities for increasing transaction volume.
3. **Customer retention:** Explore customer engagement strategies to encourage repeat purchases.
4. **Delivery optimization:** Investigate late deliveries and identify possible fulfilment bottlenecks.
5. **Customer experience:** Analyse low review scores alongside delivery and order issues.
6. **Data quality improvement:** Improve product category mapping and maintain consistent transactional records.
7. **Operational reporting:** Develop an interactive dashboard to monitor revenue, customer and delivery KPIs.

## 12. Project Limitations

- The dataset does not contain product cost information, so net profit cannot be calculated.
- Advertising expenditure is unavailable, so marketing ROI cannot be measured.
- The dataset represents historical activity from 2016–2018 and does not reflect current market performance.
- Missing timestamps limit some delivery calculations.
- Missing product category mappings affect category-level analysis.
- Repeated review identifiers require careful handling.
- Category-level AOV represents revenue per order containing that category, not necessarily total basket value.
- The analysis is descriptive and does not establish causation.

## 13. Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| SQL | Business analysis and querying |
| SQLite | Relational data storage |
| Power BI | Interactive business dashboard (planned) |
| Git & GitHub | Version control and project publishing |

## 14. Project Structure

```text
business-performance-intelligence/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── python/
│   ├── data_cleaning.py
│   ├── exploratory_analysis.py
│   ├── kpi_analysis.py
│   ├── visualization.py
│   ├── data_quality.py
│   └── review_validation.py
│
├── sql/
│   ├── schema.sql
│   └── analysis.sql
│
├── powerbi/
│
├── reports/
│
├── docs/
│   └── business_insights.md
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## 15. Project Status

- [x] Dataset acquisition and loading
- [x] Data exploration
- [x] SQLite database creation
- [x] SQL revenue analysis
- [x] Product category analysis
- [x] Category-level AOV analysis
- [x] Python KPI analysis
- [x] Revenue and category visualizations
- [x] Data-quality audit
- [x] Review duplicate validation
- [x] Business insights documentation
- [x] GitHub repository publication
- [ ] Power BI dashboard
- [ ] Final dashboard validation and project presentation

## 16. Dataset Attribution

**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Source:** [Kaggle – Olist Brazilian E-Commerce Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)

Dataset licence: **CC BY-NC-SA 4.0**.

The dataset is credited to its original publisher. Users should review the licence terms before redistribution or commercial use of the dataset or covered derivative materials.

---

**Project:** Business Performance & Revenue Intelligence  
**Author:** Sujan P  
**GitHub:** [https://github.com/Suju2002/Business-performance-intelligence](https://github.com/Suju2002/Business-performance-intelligence)