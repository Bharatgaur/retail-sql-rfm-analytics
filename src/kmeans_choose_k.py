import sqlite3
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

con = sqlite3.connect("data/processed/olist.db")
df = pd.read_sql("SELECT customer_unique_id, recency_days, frequency, monetary FROM customer_rfm", con)

X = pd.DataFrame({
    "recency": df.recency_days,
    "frequency": df.frequency.clip(upper=3),
    "log_monetary": np.log1p(df.monetary),
})
Xs = StandardScaler().fit_transform(X)

sample = np.random.RandomState(42).choice(len(Xs), 10000, replace=False)
print("k, inertia, silhouette")
for k in range(2, 8):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(Xs)
    sil = silhouette_score(Xs[sample], km.labels_[sample])
    print(k, round(km.inertia_), round(sil, 3))