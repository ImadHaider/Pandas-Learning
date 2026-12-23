# ============================================================
# PIVOT_TABLE FUNCTION
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")
dev = pd.read_csv("deliveries.csv", encoding="latin1")

ipl = pd.merge(
    dev,
    data,
    left_on="match_id",
    right_on="id",
    how="inner"
)

# index: values shown as rows.
# columns: values shown as columns.
# values: numeric column to summarize.
# aggfunc: aggregation operation.

# Total runs by season and batting team.
print(ipl.pivot_table(
    index="season",
    columns="batting_team",
    values="total_runs",
    aggfunc="sum"
))

# Average runs by season and batting team.
print(ipl.pivot_table(
    index="season",
    columns="batting_team",
    values="total_runs",
    aggfunc="mean"
))

# Multiple aggregation functions.
print(ipl.pivot_table(
    index="season",
    columns="batting_team",
    values="total_runs",
    aggfunc=["sum", "max", "mean"]
))

# Replace missing pivot-table results with zero.
print(ipl.pivot_table(
    index="season",
    columns="winner",
    values="total_runs",
    aggfunc="sum",
    fill_value=0
))

# margins=True can add row and column totals.
