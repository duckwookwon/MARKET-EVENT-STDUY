import os
import sqlite3
import pandas as pd

DB_PATH = "database/market.db"
OUT_DIR = "output/tables"


def run() -> None:
    # Keep this intentionally simple: a couple of summaries that are easy to explain in interviews
    os.makedirs(OUT_DIR, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    overall = pd.read_sql(
        """
        SELECT
            COUNT(*) AS n_events,
            AVG(r_1d) AS avg_1d,
            AVG(r_3d) AS avg_3d,
            AVG(r_5d) AS avg_5d,
            AVG(r_10d) AS avg_10d,
            MIN(r_5d) AS worst_5d,
            MAX(r_5d) AS best_5d
        FROM v_events_core;
        """,
        conn,
    )
    overall.to_csv(os.path.join(OUT_DIR, "summary_overall.csv"), index=False)

    by_size = pd.read_sql(
        """
        SELECT
            hike_size,
            COUNT(*) AS n_events,
            AVG(r_5d) AS avg_5d,
            AVG(r_10d) AS avg_10d
        FROM v_events_core
        GROUP BY hike_size
        ORDER BY hike_size;
        """,
        conn,
    )
    by_size.to_csv(os.path.join(OUT_DIR, "summary_by_hike_size.csv"), index=False)

    conn.close()
    print("[sql] wrote output/tables/summary_overall.csv")
    print("[sql] wrote output/tables/summary_by_hike_size.csv")
