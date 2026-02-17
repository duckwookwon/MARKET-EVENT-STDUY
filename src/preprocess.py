import os
import numpy as np
import pandas as pd

RAW_DIR = "data_raw"
OUT_DIR = "data_processed"

STOCK_RAW = "stock_prices_daily.csv"
MACRO_RAW = "macro_data_25yrs.csv"


def _norm_date(series: pd.Series) -> pd.Series:
    # Stock dates include timezone offsets; normalize to midnight and strip tz
    dt = pd.to_datetime(series, errors="coerce", utc=True)
    return dt.dt.tz_convert(None).dt.normalize()


def _pick_proxy_ticker(stock: pd.DataFrame) -> str:
    # Prefer SPY if present; otherwise choose the ticker with the most rows (longest history in this file)
    tickers = stock["Ticker"].astype(str)
    if (tickers == "SPY").any():
        return "SPY"
    return tickers.value_counts().idxmax()


def run() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)

    stock = pd.read_csv(os.path.join(RAW_DIR, STOCK_RAW))
    macro = pd.read_csv(os.path.join(RAW_DIR, MACRO_RAW))

    # Dates
    stock["Date"] = _norm_date(stock["Date"])
    macro["Date"] = _norm_date(macro["Date"])

    # Choose a single "market proxy" series
    proxy = _pick_proxy_ticker(stock)
    print("[preprocess] proxy ticker:", proxy)

    s = stock[stock["Ticker"].astype(str) == proxy].copy()
    s = s.sort_values("Date")
    s = s.dropna(subset=["Date", "Close"])

    # Simple daily return (no fancy adjustments here)
    s["ret"] = s["Close"].pct_change()

    # Macro series: use Fed Funds Rate as the event driver
    m = macro.sort_values("Date").copy()
    m["ffr"] = m["Fed Funds Rate"]
    m["ffr_change"] = m["ffr"].diff()

    # Events: days where Fed Funds Rate increases vs prior row
    events = m.loc[m["ffr_change"] > 0, ["Date", "ffr", "ffr_change"]].copy()

    # Align on overlapping date range 
    start = max(s["Date"].min(), m["Date"].min())
    end = min(s["Date"].max(), m["Date"].max())
    s = s[(s["Date"] >= start) & (s["Date"] <= end)].copy()
    events = events[(events["Date"] >= start) & (events["Date"] <= end)].copy()

    # Compute forward cumulative returns on training days
    s = s.reset_index(drop=True)
    stock_dates = s["Date"].to_numpy()

    def next_trading_idx(event_date: pd.Timestamp) -> int | None:
        pos = np.searchsorted(stock_dates, np.datetime64(event_date), side="left")
        if pos >= len(stock_dates):
            return None
        return int(pos)

    def fwd_cum(start_idx: int, horizon: int) -> float:
        # Return from next trading day through horizon trading days \
        a = start_idx + 1
        b = start_idx + horizon
        if b >= len(s):
            return np.nan
        w = s.loc[a:b, "ret"].dropna()
        if w.empty:
            return np.nan
        return (1 + w).prod() - 1

    rows = []
    for _, e in events.iterrows():
        idx = next_trading_idx(e["Date"])
        if idx is None:
            continue
        rows.append(
            {
                "event_date": e["Date"],
                "event_trading_date": s.loc[idx, "Date"],
                "ffr": float(e["ffr"]),
                "ffr_change": float(e["ffr_change"]),
                "r_1d": fwd_cum(idx, 1),
                "r_3d": fwd_cum(idx, 3),
                "r_5d": fwd_cum(idx, 5),
                "r_10d": fwd_cum(idx, 10),
            }
        )

    ev = pd.DataFrame(rows)

    # Split by hike size (median split)
    if not ev.empty:
        med = ev["ffr_change"].median()
        ev["hike_size"] = np.where(ev["ffr_change"] > med, "Large", "Small")
    else:
        ev["hike_size"] = pd.Series(dtype=str)

    # Save processed tables
    s_out = s[["Date", "Close", "ret"]].copy()
    s_out.insert(1, "Ticker", proxy)

    s_out.to_csv(os.path.join(OUT_DIR, "stock_market_proxy.csv"), index=False)
    m.to_csv(os.path.join(OUT_DIR, "macro_clean.csv"), index=False)
    ev.to_csv(os.path.join(OUT_DIR, "events_eventstudy.csv"), index=False)

    print("[preprocess] wrote data_processed/stock_market_proxy.csv")
    print("[preprocess] wrote data_processed/macro_clean.csv")
    print("[preprocess] wrote data_processed/events_eventstudy.csv")
