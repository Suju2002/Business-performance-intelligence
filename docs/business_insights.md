# Business Performance & Revenue Intelligence

## 1. Project Overview

This project analyses the Olist Brazilian E-Commerce Public Dataset to understand business performance, revenue trends, product category performance and order behaviour.

**Business domain:** E-Commerce, Supply Chain & Logistics  
**Tools:** Python, Pandas, SQL, SQLite, Power BI  
**Dataset:** Olist Brazilian E-Commerce Public Dataset  
**Analysis period:** 2016–2018

## 2. Dataset Overview

- Total orders: 99,441
- Delivered orders: 96,478
- Cancelled orders: 625
- Unavailable orders: 609

## 3. Revenue Analysis

- Total merchandise revenue across all order statuses: R$13,591,643.70
- Delivered-order merchandise revenue: R$13,221,498.11
- Average merchandise revenue per delivered order: R$137.04

Note: Merchandise revenue excludes freight charges.

## 4. Product Category Performance

Top-performing categories by delivered merchandise revenue:

| Category | Revenue (R$) |
|---|---:|
| Health & Beauty | 1,233,131.72 |
| Watches & Gifts | 1,166,176.98 |
| Bed, Bath & Table | 1,023,434.76 |
| Sports & Leisure | 954,852.55 |
| Computers & Accessories | 888,724.61 |

### Key Findings

- Health & Beauty generated the highest category revenue.
- Bed, Bath & Table recorded the highest order count among the top 10 categories.
- Watches & Gifts demonstrated strong revenue performance with fewer orders than several other leading categories.

## 5. Category-Level Average Order Value

Highest category-level average revenue per order:

| Category | Average Order Value (R$) |
|---|---:|
| Computers | 1,235.50 |
| Small Appliances – Home Oven & Coffee | 647.08 |
| Home Appliances 2 | 475.57 |
| Agro Industry & Commerce | 398.68 |
| Kitchen Appliances & Food Preparation | 302.59 |

### Key Finding

Computers has the highest average revenue per order, while Health & Beauty leads in total revenue. This demonstrates the difference between transaction value and overall sales volume.

## 6. Data Quality Observation

Some products have missing category information.

- Missing category revenue: R$170,726.63
- Affected orders: 1,392

These records should be disclosed in the final analysis.

## 7. Business Recommendations

1. Monitor high-revenue categories to understand their contribution to overall sales.
2. Investigate high-AOV categories for opportunities to increase order volume.
3. Analyse low-performing categories to identify possible operational or assortment issues.
4. Monitor delivery performance alongside revenue to understand customer experience.
5. Improve product category mapping to reduce missing classification data.

## 8. Limitations

- The dataset does not provide product cost, so net profit cannot be calculated.
- It does not provide advertising expenditure, so marketing ROI cannot be measured.
- Category AOV represents revenue per order containing that category, not necessarily the total basket value.
- Findings describe the available dataset and do not establish causation.

## 9. Project Status

- [x] Dataset loading
- [x] SQLite database creation
- [x] SQL revenue analysis
- [x] Product category analysis
- [x] Category-level AOV analysis
- [ ] Python analysis and validation
- [ ] Power BI dashboard
- [ ] Final project documentation
- [ ] GitHub publication

## 10. Dataset Attribution

Dataset: Olist Brazilian E-Commerce Public Dataset, available on Kaggle.

Dataset licence: CC BY-NC-SA 4.0. Refer to the original dataset terms before redistribution or commercial use.