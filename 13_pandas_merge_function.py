# ============================================================
# MERGE FUNCTION
# ============================================================
import pandas as pd

# Read both IPL datasets.
data = pd.read_csv("matches.csv")
dev = pd.read_csv("deliveries.csv", encoding="latin1")

# matches.csv contains match id in "id".
# deliveries.csv contains match id in "match_id".
# These columns represent the same match identifier.
ipl = pd.merge(
    dev,
    data,
    left_on="match_id",
    right_on="id",
    how="inner"
)

print("Merged shape:", ipl.shape)
print(ipl.head())

# Total runs by batting team.
print(ipl.groupby("batting_team")["total_runs"]
      .sum().sort_values(ascending=False).head(5))

# Total runs by season and batting team.
print(ipl.groupby(["season", "batting_team"])["total_runs"].sum())

# Total runs grouped by match winner.
print(ipl.groupby("winner")["total_runs"].sum())

# Common merge types:
# inner: Keep matching keys from both DataFrames.
# left: Keep all rows from the left DataFrame.
# right: Keep all rows from the right DataFrame.
# outer: Keep all keys from both DataFrames.
