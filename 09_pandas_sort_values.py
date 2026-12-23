# ============================================================
# SORT_VALUES FUNCTION
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# Sort by season in ascending order.
print(data.sort_values(by="season"))

# Sort by season in descending order.
print(data.sort_values(by="season", ascending=False))

# Sort using more than one column.
print(data.sort_values(
    by=["season", "win_by_runs"],
    ascending=[True, False]
))

# Sorting returns a new DataFrame unless inplace=True is used.
