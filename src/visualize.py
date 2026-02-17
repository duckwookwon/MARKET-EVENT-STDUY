import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

OUT_FIG = "output/figures"


def run() -> None:
    os.makedirs(OUT_FIG, exist_ok=True)

    ev = pd.read_csv("data_processed/events_eventstudy.csv")

    # Distribution of 5D event returns
    plt.figure(figsize=(8, 5))
    sns.histplot(ev["r_5d"].dropna(), bins=20, kde=True)
    plt.title("5D Returns After Fed Funds Rate Hikes")
    plt.xlabel("5D cumulative return (trading days)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_FIG, "hist_5d_returns.png"))
    plt.close()

    # Compare Small vs Large hikes
    if "hike_size" in ev.columns and not ev.empty:
        plt.figure(figsize=(7, 5))
        sns.boxplot(data=ev, x="hike_size", y="r_5d")
        plt.title("5D Returns by Hike Size (Median Split)")
        plt.xlabel("Hike size")
        plt.ylabel("5D cumulative return")
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_FIG, "box_5d_by_hike_size.png"))
        plt.close()

    print("[viz] wrote output/figures/")
