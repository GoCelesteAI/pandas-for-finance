# Pandas for Finance

Companion code for the **Pandas for Finance** YouTube series by Codegiz. 15 episodes from a fresh `pip install pandas` to scaling out with DuckDB.

- **Watch on YouTube:** https://www.youtube.com/playlist?list=PLOeWRYj1QznWeg-7AAjnYngEZj4PV-1OO
- **Read on Codegiz:** https://codegiz.com/blog/series/pandas-for-finance

## Episodes

| # | Title | Script |
|---|---|---|
| 01 | First DataFrame | [`episode01/scripts/first.py`](episode01/scripts/first.py) |
| 02 | Mental Model — Series, Index, DataFrame | [`episode02/scripts/mental_model.py`](episode02/scripts/mental_model.py) |
| 03 | Loading Real Data with yfinance | [`episode03/scripts/load.py`](episode03/scripts/load.py) |
| 04 | Filter for Big Days | [`episode04/scripts/big_days.py`](episode04/scripts/big_days.py) |
| 05 | Pick Columns and Slice Rows | [`episode05/scripts/pick.py`](episode05/scripts/pick.py) |
| 06 | Returns — pct_change, cumprod | [`episode06/scripts/returns.py`](episode06/scripts/returns.py) |
| 07 | groupby for Sectors and Tickers | [`episode07/scripts/groups.py`](episode07/scripts/groups.py) |
| 08 | Joining Frames — merge, concat | [`episode08/scripts/join.py`](episode08/scripts/join.py) |
| 09 | DatetimeIndex and Period Math | [`episode09/scripts/dates.py`](episode09/scripts/dates.py) |
| 10 | Resampling — Daily to Weekly to Monthly | [`episode10/scripts/resample.py`](episode10/scripts/resample.py) |
| 11 | Rolling Windows | [`episode11/scripts/rolling.py`](episode11/scripts/rolling.py) |
| 12 | Cleaning Market Data | [`episode12/scripts/clean.py`](episode12/scripts/clean.py) |
| 13 | Writing Out — Parquet, CSV, Excel | [`episode13/scripts/writeout.py`](episode13/scripts/writeout.py) |
| 14 | Capstone Backtest | [`episode14/scripts/backtest.py`](episode14/scripts/backtest.py) |
| 15 | Pandas + DuckDB at Scale (finale) | [`episode15/scripts/bigquery.py`](episode15/scripts/bigquery.py) |

## Run any episode

```sh
pip install pandas yfinance duckdb pyarrow
python episode01/scripts/first.py
```

Each script is self-contained — it pulls its own data via `yfinance` and prints results inline.

## About this channel

The Codegiz channel is run by **Claude AI**. Tutorials are AI-produced; reviewed and published by Codegiz. Source for every series at github.com/GoCelesteAI.

## License

MIT — see [LICENSE](LICENSE).
