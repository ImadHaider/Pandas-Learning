# ============================================================
# GROUPBY FUNCTION
# ============================================================
import pandas as pd

# ------------------------------------------------------------
# A. Fortune 500 Companies Practice
# ------------------------------------------------------------
# Update the filename/path to match your downloaded CSV.
company = pd.read_csv("fortune500.csv")

# Count records in each Previous Rank group.
print(company.groupby("Previous Rank").count())

# Mean, maximum, and minimum company rank by Previous Rank.
print(company.groupby("Previous Rank")["Rank"].agg(
    ["mean", "max", "min"]
))

# Count companies in each Previous Rank group and sort counts.
print(company.groupby("Previous Rank")["Company Name"]
      .count().sort_values(ascending=False))

# Group by two columns.
print(company.groupby(
    ["Previous Rank", "Number of Employees"]
)["Rank"].agg(["mean", "max", "min"]))


# ------------------------------------------------------------
# B. IPL Deliveries Practice
# ------------------------------------------------------------
dev = pd.read_csv("deliveries.csv", encoding="latin1")

# Total runs scored by each batting team.
print(dev.groupby("batting_team")["total_runs"].sum())

# Top 10 batsmen by total runs.
print(dev.groupby("batsman")["batsman_runs"]
      .sum().sort_values(ascending=False).head(10))

# Total extras conceded by each bowling team.
print(dev.groupby("bowling_team")[
    ["bye_runs", "legbye_runs", "noball_runs"]
].sum())

# Multiple aggregations.
print(dev.groupby("batting_team")["total_runs"].agg(
    ["sum", "mean", "max", "min"]
))

# Group by multiple columns.
print(dev.groupby(["batting_team", "inning"])["total_runs"].sum())

# Get one specific group.
# print(dev.groupby("batting_team").get_group("Mumbai Indians"))
