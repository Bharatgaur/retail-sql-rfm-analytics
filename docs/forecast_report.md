# Revenue forecast: baseline versus ARIMA

Data: monthly revenue (item price, delivered orders) from 2017-01 to 2018-08, 20 months. 2016 is left out because it has almost no orders.
Method: rolling-origin backtest. Train on the first 12 months, forecast the next month, then add that month and repeat (8 forecasts, 2018-01 to 2018-08).
Script: src/forecast_baseline.py. ARIMA order (1,1,0) was fixed before looking at test results.

| Model | MAE (BRL) | MAPE |
|---|---|---|
| Naive (last month) | 76,336 | 8.5% |
| Drift (last month plus average change) | 94,106 | 10.7% |
| ARIMA(1,1,0) | 62,844 | 6.9% |

ARIMA is better than the naive baseline in 5 of 8 months. Most of its advantage comes from January and February 2018;
in April and July the naive forecast was closer. With only 8 test months the improvement is suggestive, not conclusive.
Drift is worse than naive because growth slowed in 2018 (revenue stayed around 0.8 to 1.0 million BRL).

Forecast after 2018-08 (80% interval): about 850,000 BRL per month for September to November 2018
(September 698,000 to 1,002,000; November 636,000 to 1,059,000). These cannot be checked against actual data.

Limits: 20 months is too short to model yearly seasonality, so the November forecast probably understates the November peak
(November 2017 was about 988,000 BRL). Revenue is based on delivered orders only. Intervals are wide because the series is short.
![forecast](forecast.png)