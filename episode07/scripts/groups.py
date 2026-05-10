"""Episode 7 demo: groups.py — groupby + time buckets + multi-stat reports."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")
df["Date"] = pd.to_datetime(df["Date"])
df["Return"] = df.groupby("Ticker")["Adj Close"].pct_change()

print("=== Average close per ticker ===")
print(df.groupby("Ticker")["Close"].mean().sort_values(ascending=False))

print("\n=== Monthly close (last value) per ticker ===")
monthly = (
  df.groupby([df["Date"].dt.to_period("M"), "Ticker"])["Close"]
    .last()
    .unstack("Ticker")
    .tail()
)
print(monthly)

print("\n=== Multi-stat report ===")
report = df.groupby("Ticker").agg(
  AvgClose=("Close", "mean"),
  MaxClose=("Close", "max"),
  AvgVolume=("Volume", "mean"),
)
print(report.round(0))

print("\n=== Year × Ticker Annualized Return ===")
df["Year"] = df["Date"].dt.year
yoy = (
  df.groupby(["Year", "Ticker"])["Adj Close"]
    .last()
    .unstack("Ticker")
    .pct_change()
)
print(yoy.tail())
