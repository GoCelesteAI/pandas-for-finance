"""Episode 12 demo: clean.py — null audit, forward-fill, Adj Close trap, outlier scan."""
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")

print("=== Null audit ===")
nulls = df.isna().sum()
print(nulls.reset_index().rename(columns={"index": "Column", 0: "Nulls"}).to_string(index=False))

print(f"\nTotal rows:       {len(df):,}")
print(f"Tickers:          {df['Ticker'].nunique()}")
print(f"Zero-volume rows: {(df['Volume'] == 0).sum():,}")

print("\n=== Cleaning pipeline ===")
df = df.sort_values(["Ticker", "Date"])
cols = ["Open", "High", "Low", "Close", "Adj Close"]
df[cols] = df.groupby("Ticker")[cols].ffill()
df["Volume"] = df["Volume"].fillna(0)
df = df[df["Volume"] > 0].copy()
df["Ticker"] = df["Ticker"].astype("category")
print(f"Rows after clean: {len(df):,}")
print(f"Null Close:       {df['Close'].isna().sum()}")

print("\n=== Adj Close vs Close trap (AAPL) ===")
aapl = df[df["Ticker"] == "AAPL"].copy().reset_index(drop=True)
sample = aapl.iloc[[0, 250, 500, 1000, 1500, 2000]][["Date", "Close", "Adj Close"]]
sample["Diff"] = sample["Close"] - sample["Adj Close"]
print(sample.to_string(index=False))

print("\n=== 5-sigma outlier days ===")
df["Return"] = df.groupby("Ticker", observed=True)["Adj Close"].pct_change()
mu = df.groupby("Ticker", observed=True)["Return"].transform("mean")
sigma = df.groupby("Ticker", observed=True)["Return"].transform("std")
df["Z"] = (df["Return"] - mu) / sigma
big = df[df["Z"].abs() > 5].sort_values("Z").reset_index(drop=True)
print(f"Total: {len(big)} rows beyond 5 sigma")
print(big[["Date", "Ticker", "Return", "Z"]].head(5).to_string(index=False))
