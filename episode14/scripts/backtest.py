"""Episode 14 capstone: backtest.py — equal-weight 5-stock portfolio vs SPY."""
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", lambda x: f"{x:,.4f}")

PORTFOLIO = ["AAPL", "MSFT", "GOOGL", "AMZN", "NVDA"]
BENCHMARK = "SPY"
RF = 0.04

df = pd.read_parquet("data/prices.parquet")
wide = (
  df[df["Ticker"].isin(PORTFOLIO + [BENCHMARK])]
    .pivot(index="Date", columns="Ticker", values="Adj Close")
    .ffill()
)

returns = wide.pct_change().dropna()
weights = pd.Series(1 / len(PORTFOLIO), index=PORTFOLIO)
port_ret = (returns[PORTFOLIO] * weights).sum(axis=1)
bench_ret = returns[BENCHMARK]


def stats(r, rf=RF):
  mu, sd = r.mean(), r.std()
  ann_r = (1 + mu) ** 252 - 1
  ann_v = sd * (252 ** 0.5)
  wealth = (1 + r.fillna(0)).cumprod()
  dd = (wealth / wealth.expanding().max() - 1).min()
  return {
    "AnnReturn": f"{ann_r:+.2%}",
    "AnnVol":    f"{ann_v:.2%}",
    "Sharpe":    f"{(ann_r - rf) / ann_v:+.2f}",
    "MaxDD":     f"{dd:.2%}",
    "Final":     f"{wealth.iloc[-1]:.2f}x",
  }


print("=== Backtest report ===")
report = pd.DataFrame({"Portfolio": stats(port_ret), "SPY": stats(bench_ret)})
print(report.reset_index().rename(columns={"index": "Metric"}).to_string(index=False))

print("\n=== Wealth curve (last 5 days, $1 invested at start) ===")
wealth = pd.DataFrame({
  "Portfolio": (1 + port_ret).cumprod(),
  "SPY":       (1 + bench_ret).cumprod(),
})
print(wealth.tail(5).reset_index().to_string(index=False))

print("\n=== Per-stock contribution to portfolio Sharpe ===")
contrib = pd.DataFrame({
  "Ticker":    PORTFOLIO,
  "AnnReturn": [(1 + returns[t].mean()) ** 252 - 1 for t in PORTFOLIO],
  "AnnVol":    [returns[t].std() * (252 ** 0.5) for t in PORTFOLIO],
})
contrib["Sharpe"] = (contrib["AnnReturn"] - RF) / contrib["AnnVol"]
contrib = contrib.sort_values("Sharpe", ascending=False)
contrib["AnnReturn"] = contrib["AnnReturn"].map(lambda x: f"{x:+.2%}")
contrib["AnnVol"]    = contrib["AnnVol"].map(lambda x: f"{x:.2%}")
contrib["Sharpe"]    = contrib["Sharpe"].map(lambda x: f"{x:+.2f}")
print(contrib.to_string(index=False))

wealth.to_csv("/tmp/backtest_wealth.csv")
print("\n=> /tmp/backtest_wealth.csv saved")
