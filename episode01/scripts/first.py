"""Episode 1 demo: first.py — download AAPL history with yfinance.

Run:
  python first.py
"""
import yfinance as yf

df = yf.download("AAPL", start="2020-01-01", end="2025-01-01", auto_adjust=False)
print(df.head())
print(df.shape)
