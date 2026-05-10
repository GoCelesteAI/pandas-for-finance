"""Episode 5 demo: pick.py — selecting columns and slicing with .loc."""
import pandas as pd

pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")

print("=== Subset of columns ===")
print(df[["Date", "Ticker", "Close", "Volume"]].head())

print("\n=== One ticker, two columns ===")
aapl_close = df[df["Ticker"] == "AAPL"][["Date", "Close"]]
print(aapl_close.head())
print(f"Rows: {len(aapl_close)}")

print("\n=== Date-indexed slice ===")
indexed = df[df["Ticker"] == "AAPL"].set_index("Date")
print(indexed.loc["2024-01", ["Close", "Volume"]].head())

print("\n=== Drop and rename ===")
slim = (
  df.drop(columns=["Adj Close"])
    .rename(columns={"Volume": "Vol"})
)
print(slim.columns.tolist())

print("\n=== Float columns only ===")
floats = df.select_dtypes(include="number")
print(floats.dtypes)
