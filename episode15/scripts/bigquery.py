"""Episode 15 finale: bigquery.py — pandas + DuckDB hybrid pipeline."""
import time
import duckdb
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

con = duckdb.connect()

print("=== SQL on parquet (no load into pandas) ===")
t0 = time.perf_counter()
result = con.execute("""
  SELECT
    Ticker,
    DATE_TRUNC('month', Date) AS Month,
    AVG("Adj Close") AS AvgClose,
    SUM(Volume)      AS TotalVolume
  FROM 'data/prices.parquet'
  GROUP BY Ticker, Month
  ORDER BY Ticker, Month
""").df()
duck_ms = (time.perf_counter() - t0) * 1000
print(f"DuckDB aggregated {len(result):,} rows in {duck_ms:.1f} ms")

t0 = time.perf_counter()
df = pd.read_parquet("data/prices.parquet")
df["Month"] = pd.to_datetime(df["Date"]).dt.to_period("M").dt.to_timestamp()
pandas_result = (
  df.groupby(["Ticker", "Month"])
    .agg(AvgClose=("Adj Close", "mean"), TotalVolume=("Volume", "sum"))
    .reset_index()
)
pandas_ms = (time.perf_counter() - t0) * 1000
print(f"Pandas same query     {len(pandas_result):,} rows in {pandas_ms:.1f} ms")
print(f"DuckDB speedup: {pandas_ms / duck_ms:.1f}x")

print("\n=== Monthly aggregate (head) ===")
print(result.head().to_string(index=False))

print("\n=== Total volume per ticker (pandas chain on SQL result) ===")
totals = (
  result.groupby("Ticker")["TotalVolume"].sum()
        .sort_values(ascending=False)
)
print(totals.map(lambda v: f"{v/1e9:,.1f}B").reset_index().to_string(index=False))

print("\n=== Round-trip: register pandas DataFrame back to DuckDB ===")
con.register("monthly", result)
top = con.execute("""
  SELECT Ticker, MAX(TotalVolume) AS PeakMonth
  FROM monthly
  GROUP BY Ticker
  ORDER BY PeakMonth DESC
  LIMIT 5
""").df()
top["PeakMonth"] = top["PeakMonth"].map(lambda v: f"{v/1e9:,.2f}B")
print(top.to_string(index=False))
