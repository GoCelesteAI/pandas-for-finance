"""Episode 3 demo: load.py — the load_or_download pattern.

First run: downloads + caches. Second run: reads from disk in milliseconds.

  python load.py
  python load.py    # second run is instant
"""
from pathlib import Path

import pandas as pd
import yfinance as yf

CACHE = Path("data/prices.parquet")
TICKERS = ["AAPL", "MSFT", "GOOGL"]


def load_or_download() -> pd.DataFrame:
  if CACHE.exists():
    print(f"Loading from {CACHE}")
    return pd.read_parquet(CACHE)

  print("Downloading from Yahoo...")
  CACHE.parent.mkdir(parents=True, exist_ok=True)
  df = yf.download(TICKERS, start="2020-01-01", end="2025-01-01", progress=False)
  long = (
    df.stack(level=1, future_stack=True)
      .reset_index()
      .rename(columns={"level_1": "Ticker"})
      .sort_values(["Ticker", "Date"])
      .reset_index(drop=True)
  )
  long.to_parquet(CACHE)
  print(f"Cached to {CACHE}")
  return long


df = load_or_download()
print(df.head())
print(df.shape)
