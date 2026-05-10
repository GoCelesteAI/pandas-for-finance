"""Episode 2 demo: mental_model.py — five views of one DataFrame.

Run:
  python mental_model.py
"""
import pandas as pd
import yfinance as yf

pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = yf.download("AAPL", start="2024-01-01", end="2024-04-01", auto_adjust=False, multi_level_index=False)

print("=== Shape ===")
print(df.shape)

print("\n=== Index ===")
print(df.index[:3])

print("\n=== Columns ===")
print(df.columns.tolist())

print("\n=== One column (Series) ===")
print(df["Close"].head())

print("\n=== Vectorized: add a Spread column ===")
df["Spread"] = df["High"] - df["Low"]
print(df[["High", "Low", "Spread"]].head())

print("\n=== Up days only (filter preview) ===")
df["Up"] = df["Close"] > df["Open"]
print(f"Up days: {df.Up.sum()} / {len(df)}")
