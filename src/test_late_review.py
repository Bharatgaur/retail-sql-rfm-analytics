import sqlite3
import math
import pandas as pd
from scipy import stats

con = sqlite3.connect("data/processed/olist.db")
df = pd.read_sql(
    """SELECT o.is_late, r.review_score
       FROM clean_orders o JOIN clean_reviews r ON r.order_id = o.order_id
       WHERE o.is_delivered = 1""",
    con,
)

late = df[df.is_late == 1].review_score
ontime = df[df.is_late == 0].review_score
n1, n2 = len(late), len(ontime)

print(f"late:    n={n1}, mean={late.mean():.2f}")
print(f"on time: n={n2}, mean={ontime.mean():.2f}")

u, p = stats.mannwhitneyu(late, ontime, alternative="two-sided")
print(f"Mann-Whitney U={u:.0f}, p-value={p:.3g}")

# effect size: rank-biserial correlation (-1 to 1; negative = late scores are lower)
effect = 2 * u / (n1 * n2) - 1
print(f"rank-biserial effect size = {effect:.2f}")

# 95% confidence interval for the difference in means (normal approximation)
diff = late.mean() - ontime.mean()
se = math.sqrt(late.var() / n1 + ontime.var() / n2)
print(f"mean difference = {diff:.2f}  (95% CI {diff - 1.96 * se:.2f} to {diff + 1.96 * se:.2f})")