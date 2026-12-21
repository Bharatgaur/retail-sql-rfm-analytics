import sqlite3
import pandas as pd

con = sqlite3.connect("data/processed/olist.db")
s = pd.read_sql(
    """SELECT STRFTIME('%Y-%m', order_date) AS month, SUM(price) AS revenue
       FROM fact_sales
       WHERE order_date >= '2017-01-01' AND order_date < '2018-09-01'
       GROUP BY 1 ORDER BY 1""",
    con,
    index_col="month",
)["revenue"]
print("months:", len(s), "| first:", s.index[0], "| last:", s.index[-1])

START = 12  # first 12 months are the first training window
test = s.iloc[START:]

# naive: forecast for each month = previous month's actual
naive = s.shift(1)

# drift: last actual plus the average monthly change seen so far
drift = pd.Series(
    {s.index[i]: s.iloc[i - 1] + (s.iloc[i - 1] - s.iloc[0]) / (i - 1)
     for i in range(START, len(s))}
)


def metrics(actual, pred):
    err = (actual - pred).abs()
    return round(err.mean()), round((err / actual).mean() * 100, 1)


print("model, MAE (BRL), MAPE (%)")
print("naive", *metrics(test, naive.loc[test.index]))
print("drift", *metrics(test, drift.loc[test.index]))


from statsmodels.tsa.arima.model import ARIMA
import warnings

warnings.filterwarnings("ignore")

arima_preds = {}
for i in range(START, len(s)):
    train = s.iloc[:i].reset_index(drop=True)
    fit = ARIMA(train, order=(1, 1, 0)).fit()
    arima_preds[s.index[i]] = float(fit.forecast(1).iloc[0])
arima = pd.Series(arima_preds)

print("arima(1,1,0)", *metrics(test, arima.loc[test.index]))


cmp = pd.DataFrame({
    "actual": test,
    "naive": naive.loc[test.index],
    "arima": arima.loc[test.index],
}).round(0)
cmp["naive_err"] = (cmp.actual - cmp.naive).abs()
cmp["arima_err"] = (cmp.actual - cmp.arima).abs()
print(cmp)
print("ARIMA better in", int((cmp.arima_err < cmp.naive_err).sum()), "of", len(cmp), "months")

final = ARIMA(s.reset_index(drop=True), order=(1, 1, 0)).fit()
fc = final.get_forecast(3).summary_frame(alpha=0.2)
print("forecast for the next 3 months after 2018-08 (80% interval):")
print(fc[["mean", "mean_ci_lower", "mean_ci_upper"]].round(0))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 4.5))
ax.plot(range(len(s)), s.values / 1000, marker="o", label="Actual")
ax.plot(range(START, len(s)), arima.values / 1000, marker="x", linestyle="--",
        label="ARIMA, one month ahead (backtest)")
fx = list(range(len(s), len(s) + 3))
ax.plot(fx, fc["mean"].values / 1000, marker="o", linestyle="--", label="ARIMA forecast")
ax.fill_between(fx, fc["mean_ci_lower"].values / 1000, fc["mean_ci_upper"].values / 1000,
                alpha=0.2, label="80% interval")
labels = list(s.index) + ["2018-09", "2018-10", "2018-11"]
ax.set_xticks(range(len(labels)))
ax.set_xticklabels(labels, rotation=60, ha="right")
ax.set_ylabel("Revenue (thousand BRL)")
ax.set_title("Monthly revenue: actual, ARIMA backtest and 3-month forecast")
ax.legend()
fig.tight_layout()
fig.savefig("docs/forecast.png", dpi=150)
print("saved docs/forecast.png")