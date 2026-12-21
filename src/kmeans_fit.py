import sqlite3
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

con = sqlite3.connect("data/processed/olist.db")
df = pd.read_sql("SELECT customer_unique_id, recency_days, frequency, monetary FROM customer_rfm", con)

X = pd.DataFrame({
    "recency": df.recency_days,
    "frequency": df.frequency.clip(upper=3),
    "log_monetary": np.log1p(df.monetary),
})
Xs = StandardScaler().fit_transform(X)

km = KMeans(n_clusters=4, n_init=10, random_state=42).fit(Xs)
df["cluster"] = km.labels_

profile = df.groupby("cluster").agg(
    customers=("customer_unique_id", "count"),
    avg_recency_days=("recency_days", "mean"),
    avg_frequency=("frequency", "mean"),
    avg_monetary=("monetary", "mean"),
    total_revenue=("monetary", "sum"),
).round(1)
print(profile)

seg = pd.read_sql("SELECT customer_unique_id, segment FROM customer_segments", con)
merged = df.merge(seg, on="customer_unique_id")
print(pd.crosstab(merged.segment, merged.cluster))

df[["customer_unique_id", "cluster"]].to_sql("customer_clusters", con, if_exists="replace", index=False)
con.close()