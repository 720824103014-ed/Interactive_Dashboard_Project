"""Generate a realistic synthetic business dataset (>=1000 rows)."""
import numpy as np
import pandas as pd
from pathlib import Path

RNG = np.random.default_rng(42)

CATEGORIES = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Beauty", "Sports", "Toys", "Grocery"]
REGIONS = ["North", "South", "East", "West", "Central"]

def generate(n_rows: int = 1500, out_path: str = "data/business_data.csv") -> pd.DataFrame:
    dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
    df = pd.DataFrame({
        "Date": RNG.choice(dates, n_rows),
        "Region": RNG.choice(REGIONS, n_rows),
        "ProductCategory": RNG.choice(CATEGORIES, n_rows, p=[.18,.16,.14,.08,.12,.12,.1,.1]),
        "Orders": RNG.integers(1, 60, n_rows),
        "CustomerCount": RNG.integers(1, 50, n_rows),
        "Discounts": np.round(RNG.uniform(0, 0.35, n_rows), 2),
        "MarketingSpend": np.round(RNG.uniform(50, 5000, n_rows), 2),
        "CustomerSatisfaction": np.round(RNG.uniform(2.5, 5.0, n_rows), 2),
    })
    # Sales depends on orders, marketing, seasonality
    month = pd.to_datetime(df["Date"]).dt.month
    season = 1 + 0.25 * np.sin((month - 1) / 12 * 2 * np.pi)
    base = df["Orders"] * RNG.uniform(40, 220, n_rows)
    df["Sales"] = np.round(base * season * (1 - df["Discounts"]) + df["MarketingSpend"] * 0.3, 2)
    df["Revenue"] = np.round(df["Sales"] * RNG.uniform(1.0, 1.25, n_rows), 2)
    df["Profit"] = np.round(df["Revenue"] * RNG.uniform(0.05, 0.3, n_rows) - df["MarketingSpend"] * 0.2, 2)

    # Inject realistic data quality issues
    df.loc[RNG.choice(n_rows, 25, replace=False), "CustomerSatisfaction"] = np.nan
    df.loc[RNG.choice(n_rows, 15, replace=False), "MarketingSpend"] = np.nan
    df = pd.concat([df, df.sample(10, random_state=1)], ignore_index=True)  # duplicates

    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"[OK] {len(df)} rows written -> {out_path}")
    return df

if __name__ == "__main__":
    generate()
