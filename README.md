#  Interactive Business Insights Dashboard

A professional, internship-ready end-to-end project that builds an **interactive business dashboard** using **Python + Streamlit + Plotly**. It covers data generation, cleaning, EDA, KPIs, interactive filters, advanced analytics (forecast, segmentation, anomalies), and deployment.

##  Features
- KPI cards: Revenue, Profit, Orders, Customers, Growth %
- Filters: Date range, Region, Category, Sales range
- Charts: Line, Bar, Pie, Heatmap, Scatter, Area, Top Products, Box
- Advanced analytics: Linear forecast, KMeans segmentation, anomaly detection
- Downloadable filtered data, responsive layout, custom theme

##  Tech Stack
Python · Pandas · NumPy · Matplotlib · Seaborn · Plotly · Streamlit · Scikit-learn

## 🗂 Project Structure
```
Interactive_Dashboard_Project/
├── data/                  # raw + cleaned CSVs
├── notebooks/             # exploratory notebooks
├── dashboard/app.py       # Streamlit dashboard
├── src/                   # generate, clean, eda, analytics modules
├── outputs/               # EDA charts + KPI summary
├── reports/               # business reports
├── assets/                # screenshots
├── app.py                 # entry wrapper
├── main.py                # full pipeline runner
├── requirements.txt
└── README.md
```

##  Installation
```bash
git clone <your-repo-url>
cd Interactive_Dashboard_Project
pip install -r requirements.txt
```

##  Run
```bash
python main.py                  # generate data + clean + EDA
streamlit run app.py            # launch dashboard
```

##  Outputs
- `data/business_data_clean.csv` — cleaned dataset
- `outputs/*.png` — EDA visualizations
- `outputs/kpi_summary.csv` — headline KPIs
- `reports/final_report.md` — business report

##  Deploy on Streamlit Cloud
1. Push to GitHub
2. Visit https://share.streamlit.io → New app
3. Select repo + branch + `app.py` → Deploy

##  Future Enhancements
- Live database connection (Postgres / BigQuery)
- Auth + role-based dashboards
- Prophet / ARIMA forecasting
- Auto-emailed weekly KPI digest
