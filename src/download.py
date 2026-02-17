import os
import shutil
import kagglehub

RAW_DIR = "data_raw"

STOCK_DS = "asadullahcreative/us-stock-market-historical-ohlcv-dataset"
MACRO_DS = "eswaranmuthu/u-s-economic-vital-signs-25-years-of-macro-data"

STOCK_FILE = "stock_prices_daily.csv"
MACRO_FILE = "macro_data_25yrs.csv"


def run() -> None:
    os.makedirs(RAW_DIR, exist_ok=True)

    stock_path = kagglehub.dataset_download(STOCK_DS)
    macro_path = kagglehub.dataset_download(MACRO_DS)

    shutil.copy(os.path.join(stock_path, STOCK_FILE), os.path.join(RAW_DIR, STOCK_FILE))
    shutil.copy(os.path.join(macro_path, MACRO_FILE), os.path.join(RAW_DIR, MACRO_FILE))

    print("[download] ready:", os.path.join(RAW_DIR, STOCK_FILE))
    print("[download] ready:", os.path.join(RAW_DIR, MACRO_FILE))
