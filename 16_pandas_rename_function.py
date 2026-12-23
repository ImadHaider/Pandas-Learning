# ============================================================
# RENAME FUNCTION
# ============================================================
import pandas as pd

dev = pd.read_csv("deliveries.csv", encoding="latin1")

# Rename one column (returns a new DataFrame).
renamed = dev.rename(columns={
    "batsman_runs": "player_runs"
})
print(renamed.head())

# Rename multiple columns.
renamed = dev.rename(columns={
    "batsman_runs": "player_runs",
    "bowling_team": "opponent_team",
    "total_runs": "match_runs"
})
print(renamed.head())

# Permanently update the DataFrame by assigning the result.
dev = dev.rename(columns={
    "batsman_runs": "player_runs",
    "bowler": "bowler_name",
    "extra_runs": "additional_runs",
    "total_runs": "final_runs"
})
print(dev.columns)

# A misspelled old column name is ignored by Pandas.
# Always verify column names using dev.columns.
