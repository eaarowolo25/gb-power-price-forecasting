# GB Power Price Forecasting

Explainable baselines first, ML later.

## Goal
Forecast GB day-ahead power prices, evaluate honestly out-of-sample.

## Plan
1. Data: IMRP prices, demand, wind, gas
2. Baselines: seasonal naive, moving average, linear regression
3. Metrics: MAE, RMSE, by hour
4. Later: gradient boosting, BESS optimiser vs Modo benchmark

## Progress
### 19 Dec 2026:
     - LCCC IMRP hourly data 2021-2026 cleaned, UTC timestamps handling BST clock-change days, loaded into SQLite (51.8k rows), project packaged with pyproject.toml (pip install -e)

## Next
    - Baseline model - seasonal naive (same hour last week) + lag features, evalue MAE/RMSE on 2026 holdout
