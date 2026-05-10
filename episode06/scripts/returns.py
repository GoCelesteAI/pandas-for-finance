"""Episode 6 demo: returns.py — daily, cumulative, annualized, Sharpe, drawdown."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.4f}")

df = pd.read_parquet("data/prices.parquet").sort_values(["Ticker", "Date"])
df["Return"] = df.groupby("Ticker")["Adj Close"].pct_change()

aapl = df[df["Ticker"] == "AAPL"].copy()

print("=== Daily returns (head) ===")
print(aapl[["Date", "Adj Close", "Return"]].head())

print("\n=== Wealth curve ===")
aapl["Wealth"] = (1 + aapl["Return"].fillna(0)).cumprod()
print(aapl[["Date", "Wealth"]].tail())

print("\n=== Stats ===")
mean_daily = aapl["Return"].mean()
std_daily = aapl["Return"].std()
annual_return = (1 + mean_daily) ** 252 - 1
annual_vol = std_daily * (252 ** 0.5)
sharpe = (annual_return - 0.04) / annual_vol
print(f"Annualized return: {annual_return:.2%}")
print(f"Annualized vol:    {annual_vol:.2%}")
print(f"Sharpe (rf=4%):    {sharpe:.2f}")

print("\n=== Drawdown ===")
peak = aapl["Wealth"].expanding().max()
dd = aapl["Wealth"] / peak - 1
print(f"Max drawdown: {dd.min():.2%}")
print(f"Date: {aapl.loc[dd.idxmin(), 'Date']}")

print("\n=== All tickers, annualized return ===")
ann = (
  df.groupby("Ticker")["Return"]
    .agg(lambda r: (1 + r.mean()) ** 252 - 1)
    .sort_values(ascending=False)
)
print(ann)
