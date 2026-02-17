# Do Stocks Really Drop After Rate Hikes?

I kept hearing “rate hikes make stocks go down,” so I wanted to check it with data.  
No prediction model—just an event-style check: after each rate hike event, what did returns look like over the next few trading days?

## Data
- Daily stock prices: `stock_prices_daily.csv` (Kaggle)  
- Daily macro series: `macro_data_25yrs.csv` (Kaggle)

## Market Proxy Used
This dataset didn’t include SPY (a common market proxy). The pipeline automatically picked the ticker with the most available data, and in this run it selected **AAPL**.  
So the results below should be read as **AAPL’s reaction**, not “the whole market.”

## What I Did
- Defined a “rate hike event” as a day when **Fed Funds Rate** increased vs. the previous day  
- Computed forward cumulative returns over **1 / 3 / 5 / 10 trading days** after each event  
- Split events into **Large vs Small** hikes using the median rate change (for a simple comparison)

## Results

### Overall (24 events)
- Average forward returns  
  - **1D: +0.61%**  
  - **3D: +0.61%**  
  - **5D: +0.47%**  
  - **10D: +0.96%**
- 5D outcomes ranged from **-8.08% (worst)** to **+5.71% (best)**

Note: The 5D histogram shows mixed outcomes (not only negative). In this sample, “rate hike ⇒ immediate drop” wasn’t consistently true.

### By Hike Size (12 events each)
- **Large hikes:** avg **-0.60% (5D)**, **-0.73% (10D)**  
- **Small hikes:** avg **+1.55% (5D)**, **+2.64% (10D)**  

Note: In the boxplot, Large hikes show more downside cases, while Small hikes are generally higher on average. This is a small sample, so I treat it as a pattern—not a strong conclusion.

## Outputs
### Tables
- `data_processed/events_eventstudy.csv`
- `output/tables/summary_overall.csv`
- `output/tables/summary_by_hike_size.csv`

### Figures
- `output/figures/hist_5d_returns.png`
- `output/figures/box_5d_by_hike_size.png`

## Limitations / Next Steps
- AAPL is a single-stock proxy → next step is an equal-weight “market-like” proxy across many tickers  
- Events are defined by “rate value increased that day,” which may not match announcement timing  
- Only 24 events → interpret cautiously
