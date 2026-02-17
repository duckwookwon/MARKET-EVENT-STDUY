import os

from src.download import run as download
from src.inspect import run as inspect
from src.preprocess import run as preprocess
from src.build_db import run as build_db
from src.sql_summary import run as sql_summary
from src.visualize import run as visualize


def main() -> None:
    # Create output dirs up front so later steps can just write files
    os.makedirs("output/tables", exist_ok=True)
    os.makedirs("output/figures", exist_ok=True)

    download()
    inspect()
    preprocess()
    build_db()
    sql_summary()
    visualize()

    print("\n[done] run complete")
    print(" - output/tables/")
    print(" - output/figures/")
    print(" - database/market.db")


if __name__ == "__main__":
    main()
