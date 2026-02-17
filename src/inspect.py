import os
import pandas as pd

RAW_DIR = "data_raw"


def run() -> None:
    # Quick sanity check: columns + a tiny sample
    stock_path = os.path.join(RAW_DIR, "stock_prices_daily.csv")
    macro_path = os.path.join(RAW_DIR, "macro_data_25yrs.csv")

    s = pd.read_csv(stock_path, nrows=3)
    m = pd.read_csv(macro_path, nrows=3)

    print("[inspect] stock columns:", s.columns.tolist())
    print("[inspect] macro columns:", m.columns.tolist())
    print("[inspect] stock sample:\n", s)
    print("[inspect] macro sample:\n", m)
