"""Episode 4 demo: big_days.py — boolean filtering on AAPL prices."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.4f}")

df = pd.read_parquet("data/prices.parquet")
aapl = df[df["Ticker"] == "AAPL"].copy()
aapl["Return"] = aapl["Close"].pct_change()

print("=== Big up days (>3%) ===")
big_up = aapl.query("Return > 0.03")
print(big_up[["Date", "Close", "Return"]].head(10))

print("\n=== Big up + high volume ===")
big_active = aapl.query("Return > 0.03 and Volume > 1e8")
print(f"Count: {len(big_active)}")

print("\n=== Top 5 by daily return ===")
print(aapl.nlargest(5, "Return")[["Date", "Return"]])

print("\n=== Q1 2024 only ===")
q1 = aapl.set_index("Date").loc["2024-01":"2024-03"]
print(f"Q1 2024 days: {len(q1)}")
print(f"Q1 2024 avg close: {q1['Close'].mean():,.2f}")
