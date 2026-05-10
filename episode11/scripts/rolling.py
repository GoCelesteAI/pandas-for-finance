"""Episode 11 demo: rolling.py — moving averages, Bollinger, rolling vol, drawdown."""
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")
aapl = df[df["Ticker"] == "AAPL"].copy().set_index("Date").sort_index()
aapl["Return"] = aapl["Close"].pct_change()

print("=== 50 / 200 day moving averages (tail) ===")
aapl["MA50"] = aapl["Close"].rolling(50).mean()
aapl["MA200"] = aapl["Close"].rolling(200).mean()
print(aapl[["Close", "MA50", "MA200"]].tail().reset_index().to_string(index=False))

print("\n=== Bollinger Bands (20-day, 2 sigma) ===")
m = aapl["Close"].rolling(20).mean()
s = aapl["Close"].rolling(20).std()
aapl["BBLower"] = m - 2 * s
aapl["BBMid"] = m
aapl["BBUpper"] = m + 2 * s
print(aapl[["Close", "BBLower", "BBMid", "BBUpper"]].tail().reset_index().to_string(index=False))

print("\n=== Rolling 30-day volatility, annualized ===")
aapl["Vol30"] = aapl["Return"].rolling(30).std() * (252 ** 0.5)
vol_pct = aapl["Vol30"].tail().map(lambda x: f"{x:.2%}")
print(vol_pct.reset_index().to_string(index=False))

print("\n=== Drawdown ===")
aapl["Wealth"] = (1 + aapl["Return"].fillna(0)).cumprod()
aapl["Peak"] = aapl["Wealth"].expanding().max()
aapl["DD"] = aapl["Wealth"] / aapl["Peak"] - 1
worst = aapl["DD"].min()
worst_date = aapl["DD"].idxmin().date()
print(f"Max drawdown: {worst:.2%} on {worst_date}")
