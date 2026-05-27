"""Data cleaning utilities."""
import pandas as pd
import numpy as np
from pathlib import Path

def clean(in_path="data/business_data.csv", out_path="data/business_data_clean.csv") -> pd.DataFrame:
    df = pd.read_csv(in_path, parse_dates=["Date"])
    before = len(df)

    # 1. Duplicates
    df = df.drop_duplicates()

    # 2. Missing values
    df["CustomerSatisfaction"] = df["CustomerSatisfaction"].fillna(df["CustomerSatisfaction"].median())
    df["MarketingSpend"] = df["MarketingSpend"].fillna(df["MarketingSpend"].median())

    # 3. Type coercion
    df["Orders"] = df["Orders"].astype(int)
    df["CustomerCount"] = df["CustomerCount"].astype(int)

    # 4. Outlier capping (IQR) for Sales / Revenue / Profit
    for col in ["Sales", "Revenue", "Profit", "MarketingSpend"]:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        lo, hi = q1 - 3 * iqr, q3 + 3 * iqr
        df[col] = df[col].clip(lo, hi)

    # 5. Derived columns
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.to_period("M").astype(str)
    df["ProfitMargin"] = np.where(df["Revenue"] > 0, df["Profit"] / df["Revenue"], 0)

    # 6. Validation
    assert df["Sales"].ge(0).all(), "Negative sales after cleaning"
    assert df["Date"].notna().all(), "Null dates after cleaning"

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"[OK] Cleaned {before} -> {len(df)} rows. Saved to {out_path}")
    return df

if __name__ == "__main__":
    clean()
