# ============================================================
# ISIN FUNCTION
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# 1. Matches won by Mumbai Indians or Chennai Super Kings.
mask = data["winner"].isin([
    "Mumbai Indians",
    "Chennai Super Kings"
])
print(data[mask])

# 2. Matches played in selected cities.
mask = data["city"].isin(["Peshawar", "Mumbai", "Delhi"])
print(data[mask])

# 3. Matches where selected teams won the toss.
mask = data["toss_winner"].isin([
    "Kolkata Knight Riders",
    "Royal Challengers Bangalore",
    "Sunrisers Hyderabad"
])
print(data[mask])

# 4. Matches from selected seasons.
mask = data["season"].isin([2015, 2016, 2017])
print(data[mask])

# 5. Exclude matches won by selected teams.
mask = data["winner"].isin([
    "Mumbai Indians",
    "Chennai Super Kings",
    "Rajasthan Royals"
])
print(data[~mask])
