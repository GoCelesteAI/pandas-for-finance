"""Episode 10 demo: resample.py — daily to weekly OHLC, monthly returns, YoY."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.4f}")

df = pd.read_parquet("data/prices.parquet")
aapl = df[df["Ticker"] == "AAPL"].copy().set_index("Date").sort_index()

print("=== Weekly OHLC ===")
weekly = aapl[["Open", "High", "Low", "Close", "Volume"]].resample("W").agg({
  "Open":   "first",
  "High":   "max",
  "Low":    "min",
  "Close":  "last",
  "Volume": "sum",
})
print(weekly.tail())

print("\n=== Monthly returns ===")
monthly_close = aapl["Adj Close"].resample("ME").last()
monthly_ret = monthly_close.pct_change()
print(monthly_ret.tail(8).map(lambda x: f"{x:+.2%}" if pd.notna(x) else "—"))

print("\n=== Yearly returns (all tickers) ===")
yearly = (
  df.set_index("Date").groupby("Ticker")["Adj Close"]
    .resample("YE").last()
    .groupby(level=0)
    .pct_change()
    .dropna()
    .unstack("Ticker")
)
print(yearly.map(lambda x: f"{x:+.2%}" if pd.notna(x) else "—"))

print("\n=== Year-over-year (rolling 252-day) for AAPL ===")
aapl["YoY"] = aapl["Adj Close"].pct_change(252)
print(aapl["YoY"].tail().map(lambda x: f"{x:+.2%}"))
