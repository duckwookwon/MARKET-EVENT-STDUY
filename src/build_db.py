import os
import sqlite3
import pandas as pd

DB_DIR = "database"
DB_PATH = os.path.join(DB_DIR, "market.db")


def run() -> None:
    os.makedirs(DB_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    stock = pd.read_csv("data_processed/stock_market_proxy.csv")
    macro = pd.read_csv("data_processed/macro_clean.csv")
    events = pd.read_csv("data_processed/events_eventstudy.csv")

    stock.to_sql("stock_proxy", conn, if_exists="replace", index=False)
    macro.to_sql("macro", conn, if_exists="replace", index=False)
    events.to_sql("events", conn, if_exists="replace", index=False)

    # A small view that's handy for quick SQL summaries
    conn.execute(
        """
        CREATE VIEW IF NOT EXISTS v_events_core AS
        SELECT
            event_date,
            event_trading_date,
            ffr,
            ffr_change,
            hike_size,
            r_1d, r_3d, r_5d, r_10d
        FROM events;
        """
    )

    conn.commit()
    conn.close()

    print("[db] built:", DB_PATH)
