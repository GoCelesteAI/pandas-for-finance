"""Episode 8 demo: join.py — merge prices with sector_map, aggregate by sector."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.4f}")

prices = pd.read_parquet("data/prices.parquet")
sectors = pd.read_csv("data/sector_map.csv")

print("=== Sector lookup ===")
print(sectors)

print("\n=== Joined DataFrame ===")
df = prices.merge(sectors, on="Ticker", how="left")
print(df.head())
print(f"Rows: {len(df)} (should equal {len(prices)})")

print("\n=== Daily return per sector ===")
df["Return"] = df.groupby("Ticker")["Adj Close"].pct_change()
sector_ret = df.groupby("Sector")["Return"].mean().sort_values(ascending=False)
print(sector_ret)

print("\n=== Annualized return per sector ===")
ann = (1 + sector_ret) ** 252 - 1
print(ann.map(lambda x: f"{x:.2%}"))

print("\n=== Validate one-to-many ===")
merged = prices.merge(sectors, on="Ticker", validate="many_to_one")
print(f"Validated: {len(merged)} rows")
