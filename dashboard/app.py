"""Streamlit Interactive Business Dashboard."""
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st

# Allow importing src/
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from src.analytics import forecast_sales, segment_customers, detect_anomalies

st.set_page_config(page_title="Business Insights Dashboard", page_icon="📊", layout="wide")

# ---------- Theme ----------
PRIMARY = "#2E86AB"
ACCENT = "#F18F01"
st.markdown(f"""
<style>
.block-container {{padding-top: 1.5rem;}}
[data-testid="stMetric"] {{background:#fff;border:1px solid #e6e6e6;border-radius:12px;padding:14px;box-shadow:0 1px 3px rgba(0,0,0,.05);}}
[data-testid="stMetricLabel"] {{color:#555;font-weight:600;}}
h1, h2, h3 {{color:{PRIMARY};}}
</style>
""", unsafe_allow_html=True)

# ---------- Load ----------
@st.cache_data
def load_data():
    path = ROOT / "data" / "business_data_clean.csv"
    if not path.exists():
        path = ROOT / "data" / "business_data.csv"
    return pd.read_csv(path, parse_dates=["Date"])

df = load_data()

# ---------- Sidebar filters ----------
st.sidebar.header("🔎 Filters")
min_d, max_d = df["Date"].min(), df["Date"].max()
date_range = st.sidebar.date_input("Date range", (min_d, max_d), min_value=min_d, max_value=max_d)
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
cats = st.sidebar.multiselect("Category", sorted(df["ProductCategory"].unique()), default=sorted(df["ProductCategory"].unique()))
s_min, s_max = float(df["Sales"].min()), float(df["Sales"].max())
sales_range = st.sidebar.slider("Sales range", s_min, s_max, (s_min, s_max))

mask = (
    df["Date"].between(pd.to_datetime(date_range[0]), pd.to_datetime(date_range[-1]))
    & df["Region"].isin(regions)
    & df["ProductCategory"].isin(cats)
    & df["Sales"].between(*sales_range)
)
f = df[mask]

# ---------- Header ----------
st.title("📊 Business Insights Dashboard")
st.caption("Interactive KPIs, trends, and analytics for data-driven decisions.")

if f.empty:
    st.warning("No data for current filters."); st.stop()

# ---------- KPIs ----------
prev = df[df["Date"] < f["Date"].min() + (f["Date"].max() - f["Date"].min())/2]
growth = ((f["Revenue"].sum() - prev["Revenue"].sum()) / max(prev["Revenue"].sum(), 1)) * 100

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Revenue", f"${f['Revenue'].sum():,.0f}")
c2.metric("Total Profit", f"${f['Profit'].sum():,.0f}")
c3.metric("Total Orders", f"{f['Orders'].sum():,}")
c4.metric("Customers", f"{f['CustomerCount'].sum():,}")
c5.metric("Growth %", f"{growth:,.1f}%")

st.divider()

# ---------- Row 1: trends ----------
col1, col2 = st.columns([2, 1])
with col1:
    trend = f.groupby(f["Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    trend["Date"] = trend["Date"].astype(str)
    fig = px.line(trend, x="Date", y="Sales", markers=True, title="Monthly Sales Trend",
                  color_discrete_sequence=[PRIMARY])
    st.plotly_chart(fig, use_container_width=True)
with col2:
    cat = f.groupby("ProductCategory")["Sales"].sum().reset_index()
    fig = px.pie(cat, values="Sales", names="ProductCategory", title="Category Distribution", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

# ---------- Row 2 ----------
col1, col2 = st.columns(2)
with col1:
    reg = f.groupby("Region")[["Revenue", "Profit"]].sum().reset_index()
    fig = px.bar(reg, x="Region", y=["Revenue", "Profit"], barmode="group", title="Regional Performance")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.scatter(f, x="Revenue", y="Profit", color="Region", size="Orders",
                     hover_data=["ProductCategory"], title="Revenue vs Profit",
                     trendline="ols" if len(f) > 30 else None)
    st.plotly_chart(fig, use_container_width=True)

# ---------- Row 3 ----------
col1, col2 = st.columns(2)
with col1:
    area = f.groupby(f["Date"].dt.to_period("M"))[["Revenue", "Profit"]].sum().reset_index()
    area["Date"] = area["Date"].astype(str)
    fig = px.area(area, x="Date", y=["Revenue", "Profit"], title="Growth Trends")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    num = f.select_dtypes("number").corr()
    fig = px.imshow(num, text_auto=".2f", aspect="auto", title="Correlation Heatmap",
                    color_continuous_scale="RdBu_r")
    st.plotly_chart(fig, use_container_width=True)

# ---------- Row 4: top products + CSAT ----------
col1, col2 = st.columns(2)
with col1:
    top = f.groupby("ProductCategory")["Sales"].sum().nlargest(8).reset_index()
    fig = px.bar(top, x="Sales", y="ProductCategory", orientation="h", title="Top Categories by Sales",
                 color="Sales", color_continuous_scale="Viridis")
    st.plotly_chart(fig, use_container_width=True)
with col2:
    fig = px.box(f, x="Region", y="CustomerSatisfaction", color="Region", title="Customer Satisfaction by Region")
    st.plotly_chart(fig, use_container_width=True)

# ---------- Advanced analytics ----------
with st.expander("🧠 Advanced Analytics: Forecast, Segments, Anomalies"):
    fc = forecast_sales(f, periods=3)
    st.subheader("Next 3-Month Sales Forecast"); st.dataframe(fc, use_container_width=True)
    seg = segment_customers(f); st.subheader("Regional Segments"); st.dataframe(seg, use_container_width=True)
    an = detect_anomalies(f); st.subheader(f"Sales Anomalies ({len(an)} days)"); st.dataframe(an, use_container_width=True)

# ---------- Data + download ----------
with st.expander("📄 Filtered Data Table"):
    st.dataframe(f, use_container_width=True)
    st.download_button("⬇️ Download Filtered Data (CSV)", f.to_csv(index=False),
                       file_name="filtered_business_data.csv", mime="text/csv")
