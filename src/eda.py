"""Exploratory Data Analysis -> outputs charts + insights to outputs/."""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

sns.set_theme(style="whitegrid", palette="viridis")

def run_eda(in_path="data/business_data_clean.csv", out_dir="outputs"):
    df = pd.read_csv(in_path, parse_dates=["Date"])
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)

    # Sales trend
    monthly = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum().reset_index()
    monthly["Date"] = monthly["Date"].astype(str)
    plt.figure(figsize=(11, 4))
    sns.lineplot(data=monthly, x="Date", y="Sales", marker="o")
    plt.xticks(rotation=45); plt.title("Monthly Sales Trend"); plt.tight_layout()
    plt.savefig(out / "sales_trend.png", dpi=120); plt.close()

    # Regional performance
    plt.figure(figsize=(8, 4))
    sns.barplot(data=df, x="Region", y="Revenue", estimator=sum, errorbar=None)
    plt.title("Total Revenue by Region"); plt.tight_layout()
    plt.savefig(out / "region_revenue.png", dpi=120); plt.close()

    # Category share
    cat = df.groupby("ProductCategory")["Sales"].sum()
    plt.figure(figsize=(7, 7))
    plt.pie(cat, labels=cat.index, autopct="%1.1f%%", startangle=90)
    plt.title("Sales Share by Category"); plt.tight_layout()
    plt.savefig(out / "category_share.png", dpi=120); plt.close()

    # Correlation heatmap
    plt.figure(figsize=(8, 6))
    num = df.select_dtypes("number")
    sns.heatmap(num.corr(), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Correlation Heatmap"); plt.tight_layout()
    plt.savefig(out / "correlation.png", dpi=120); plt.close()

    # Insights summary
    insights = {
        "total_revenue": float(df["Revenue"].sum()),
        "total_profit": float(df["Profit"].sum()),
        "total_orders": int(df["Orders"].sum()),
        "avg_satisfaction": float(df["CustomerSatisfaction"].mean()),
        "best_region": df.groupby("Region")["Revenue"].sum().idxmax(),
        "best_category": df.groupby("ProductCategory")["Revenue"].sum().idxmax(),
    }
    pd.Series(insights).to_csv(out / "kpi_summary.csv")
    print("[OK] EDA complete:", insights)
    return insights

if __name__ == "__main__":
    run_eda()
