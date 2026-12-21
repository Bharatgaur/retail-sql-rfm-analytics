# Customer clustering (K-Means) versus RFM segments

Features: recency (days), frequency (capped at 3), log(monetary), all standardised. 93,350 customers with a delivered order.
Choice of k: inertia drops sharply up to k = 4 and slowly after; silhouette is 0.367 at k = 4, the highest for k from 3 to 7.
(k = 2 has silhouette 0.70 but only separates one-time from repeat buyers.) Silhouette of about 0.37 means the clusters overlap.
Scripts: src/kmeans_choose_k.py and src/kmeans_fit.py (random_state = 42).

| Cluster | Customers | Avg recency (days) | Avg frequency | Avg spend (BRL) | Revenue (BRL) |
|---|---|---|---|---|---|
| Recent low spenders | 31,034 | 155 | 1.0 | 44 | 1,378,167 |
| Repeat buyers | 2,801 | 221 | 2.1 | 260 | 728,409 |
| Recent high spenders | 32,377 | 162 | 1.0 | 251 | 8,129,308 |
| Lapsed one-time buyers | 27,138 | 427 | 1.0 | 110 | 2,984,365 |

Recent high spenders are 35% of customers and 61.5% of revenue.

Agreement with RFM segments: the 2,801 repeat buyers are exactly the RFM "Repeat active" plus "Repeat lapsed" groups;
all 14,493 "New big spenders" fall in one cluster; most "Lost" customers fall in the lapsed cluster.
"At-risk big spenders" split between the lapsed cluster (8,876) and the recent high spenders (4,893).

Limits: the cluster numbers are arbitrary labels; clusters overlap; frequency has almost no spread because 97% of customers bought once.
The customer_clusters table is created by src/kmeans_fit.py after build_db.py, not by the SQL pipeline.