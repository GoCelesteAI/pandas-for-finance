"""Episode 13 demo: writeout.py — Excel single-sheet, multi-sheet, Parquet, DuckDB."""
import pandas as pd
import duckdb

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:,.2f}")

df = pd.read_parquet("data/prices.parquet")

summary = (
  df.groupby("Ticker")
    .agg(First=("Adj Close", "first"),
         Last=("Adj Close", "last"),
         AvgVol=("Volume", "mean"))
    .round(2)
)
summary["TotalReturn"] = (summary["Last"] / summary["First"] - 1).round(2)

print("=== Summary ===")
print(summary.reset_index().to_string(index=False))

print("\n=== Single-sheet Excel ===")
summary.to_excel("/tmp/summary.xlsx", sheet_name="Stats")
print("  -> /tmp/summary.xlsx")

print("\n=== Multi-sheet Excel ===")
with pd.ExcelWriter("/tmp/report.xlsx", engine="openpyxl") as writer:
  summary.to_excel(writer, sheet_name="Summary")
  for t in ["AAPL", "NVDA", "TSLA"]:
    sub = df[df["Ticker"] == t].sort_values("Date")
    sub.to_excel(writer, sheet_name=t, index=False)
print("  -> /tmp/report.xlsx (Summary + AAPL + NVDA + TSLA)")

print("\n=== Parquet ===")
df.to_parquet("/tmp/clean.parquet")
print(f"  -> /tmp/clean.parquet ({len(df):,} rows)")

print("\n=== DuckDB ===")
con = duckdb.connect("/tmp/prices.duckdb")
con.execute("CREATE OR REPLACE TABLE prices AS SELECT * FROM df")
n = con.execute("SELECT COUNT(*) FROM prices").fetchone()[0]
top = con.execute("""
  SELECT Ticker, ROUND(AVG(Volume), 0) AS avg_vol
  FROM prices GROUP BY Ticker ORDER BY avg_vol DESC LIMIT 5
""").df()
con.close()
print(f"  -> /tmp/prices.duckdb ({n:,} rows)")
print("  Top 5 by avg volume:")
print(top.to_string(index=False))
