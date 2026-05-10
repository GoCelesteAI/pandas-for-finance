"""Episode 9 demo: dates.py — components, business days, weekday returns."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")
aapl = df[df["Ticker"] == "AAPL"].copy().sort_values("Date")

print("=== Date components ===")
aapl["Year"] = aapl["Date"].dt.year
aapl["Month"] = aapl["Date"].dt.month_name()
aapl["Weekday"] = aapl["Date"].dt.day_name()
aapl["Quarter"] = aapl["Date"].dt.quarter
print(aapl[["Date", "Year", "Month", "Weekday", "Quarter"]].head())

print("\n=== Business days in 2024 ===")
biz = pd.bdate_range("2024-01-01", "2024-12-31")
print(f"{len(biz)} business days")

print("\n=== Average return by weekday ===")
aapl["Return"] = aapl["Close"].pct_change()
by_day = aapl.groupby("Weekday")["Return"].mean()
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
print(by_day.reindex(order).map(lambda x: f"{x:+.4%}"))

print("\n=== Detecting calendar gaps ===")
aapl_idx = aapl.set_index("Date")
gaps = aapl_idx.index.to_series().diff().dt.days
big_gaps = gaps[gaps > 3]
print(big_gaps.head())
