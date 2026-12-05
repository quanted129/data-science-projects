from pathlib import Path
import pandas as pd
import yfinance as yf

TICKER = "^GSPC"
START_DATE = "2016-12-01"
END_DATE = "2026-12-01"
OUTPUT_PATH = Path("data") / "snp500_2016_2026.csv"


def fetch_snp500_history(
        ticker: str = TICKER,
        start: str = START_DATE,
        end: str = END_DATE,
) -> pd.DataFrame:
    raw = yf.download(
        ticker,
        start=start,
        end=end,
        auto_adjust=False,
        progress=False,
    )

    raw.columns = raw.columns.get_level_values(0)
    data = raw[["Open", "High", "Low", "Close", "Volume"]].dropna().copy()
    data.index = pd.to_datetime(data.index)
    data.index.name = "Date"
    return data.sort_index()


if __name__ == "__main__":
    data = fetch_snp500_history()
    data.to_csv(OUTPUT_PATH)
