# ============================================================
# CORRELATION (CORR) FUNCTION
# ============================================================
import pandas as pd

dev = pd.read_csv("deliveries.csv", encoding="latin1")

# corr() calculates pairwise correlation between numeric columns.
# Correlation values range from -1 to +1.
#
# +1: Perfect positive linear correlation.
#  0: No linear correlation.
# -1: Perfect negative linear correlation.
#
# Correlation does not prove causation.

numeric_corr = dev.corr(numeric_only=True)
print(numeric_corr)

# Correlation of numeric columns with total_runs.
print(numeric_corr["total_runs"].sort_values(ascending=False))

# Compare selected columns.
print(dev[[
    "batsman_runs",
    "extra_runs",
    "total_runs"
]].corr(numeric_only=True))
