"""Optional advanced analytics: forecasting, segmentation, anomaly detection."""
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

def forecast_sales(df: pd.DataFrame, periods: int = 3) -> pd.DataFrame:
    """Simple linear forecast on monthly sales."""
    s = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    s["t"] = np.arange(len(s))
    model = LinearRegression().fit(s[["t"]], s["Sales"])
    future_t = np.arange(len(s), len(s) + periods).reshape(-1, 1)
    pred = model.predict(future_t)
    future_dates = pd.period_range(s["Date"].iloc[-1] + 1, periods=periods, freq="M")
    return pd.DataFrame({"Date": future_dates.astype(str), "ForecastSales": pred.round(2)})

def segment_customers(df: pd.DataFrame, k: int = 4) -> pd.DataFrame:
    agg = df.groupby("Region").agg(
        Revenue=("Revenue", "sum"),
        Orders=("Orders", "sum"),
        Satisfaction=("CustomerSatisfaction", "mean"),
    ).reset_index()
    X = StandardScaler().fit_transform(agg[["Revenue", "Orders", "Satisfaction"]])
    agg["Segment"] = KMeans(n_clusters=min(k, len(agg)), n_init=10, random_state=42).fit_predict(X)
    return agg

def detect_anomalies(df: pd.DataFrame, z: float = 2.5) -> pd.DataFrame:
    daily = df.groupby("Date")["Sales"].sum().reset_index()
    mu, sd = daily["Sales"].mean(), daily["Sales"].std()
    daily["Anomaly"] = (np.abs(daily["Sales"] - mu) / sd) > z
    return daily[daily["Anomaly"]]
