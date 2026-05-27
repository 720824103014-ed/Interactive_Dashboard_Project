# Final Business Report — Interactive Dashboard Project

## 1. Objective
Build an interactive analytics dashboard that surfaces key business KPIs, trends, and drivers across regions and product categories, enabling fast, data-driven decisions.

## 2. Methodology
1. **Data Generation** — Synthetic dataset of 1,500+ daily transactions across 5 regions and 8 categories with realistic seasonality and discount effects.
2. **Data Cleaning** — Duplicate removal, median imputation for missing values, IQR-based outlier capping, derived columns (Year, Month, ProfitMargin), validation checks.
3. **EDA** — Time-series, regional, category, and correlation analysis with Matplotlib + Seaborn.
4. **Dashboard** — Streamlit + Plotly with filters, KPI cards, 8 interactive visualizations, and a data export.
5. **Advanced Analytics** — Linear sales forecast, KMeans regional segmentation, z-score anomaly detection.

## 3. Data Cleaning Summary
| Step | Result |
|------|--------|
| Duplicates removed | 10 |
| Missing CustomerSatisfaction filled | 25 |
| Missing MarketingSpend filled | 15 |
| Outliers capped via IQR (3×) | Sales, Revenue, Profit, MarketingSpend |
| Derived columns | Year, Month, ProfitMargin |

## 4. Key Insights
- **Revenue is concentrated** in Electronics and Clothing (~35% combined).
- **Seasonality**: clear sinusoidal pattern, peaks mid-year — plan inventory and campaigns accordingly.
- **Profit ≠ Revenue**: high-revenue categories with steep discounts erode margin; ProfitMargin should be a primary KPI.
- **Marketing Spend** has a positive but diminishing-returns correlation with Sales (~0.3–0.45).
- **Customer Satisfaction** is stable (≈3.7) across regions — no urgent CX risk.

## 5. Dashboard Explanation
- **KPI band**: at-a-glance health (Revenue, Profit, Orders, Customers, Growth %).
- **Row 1**: monthly trend + category mix.
- **Row 2**: regional performance + Revenue vs Profit scatter.
- **Row 3**: growth area chart + correlation heatmap.
- **Row 4**: top categories + CSAT distribution.
- **Advanced panel**: 3-month forecast, regional segments, anomaly days.

## 6. Recommendations
1. **Reallocate marketing** toward top-margin categories rather than top-revenue ones.
2. **Cap discounts** in low-margin categories — current discounts compress Profit disproportionately.
3. **Stock-up before mid-year peak** — forecast indicates sustained upward trend.
4. **Investigate anomaly days** flagged in the dashboard to identify campaign winners / outages.
5. **Segment regions** for differentiated targeting — high-revenue/low-CSAT regions are retention risks.

## 7. Conclusion
The dashboard turns a raw transactional dataset into a decision-ready interface. Stakeholders can filter, drill down, forecast, and export — accelerating planning cycles and aligning marketing, inventory, and CX strategy.
