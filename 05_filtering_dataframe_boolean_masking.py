# ============================================================
# FILTERING DATAFRAME USING BOOLEAN MASKING
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# Show matches won by Mumbai Indians.
mask = data["winner"] == "Mumbai Indians"
print(data[mask])

# Show matches played in Mumbai.
mask = data["city"] == "Mumbai"
print(data[mask])

# Combine conditions with & (AND).
mask = (data["season"] >= 2015) & (data["season"] <= 2017)
print(data[mask])

# Combine conditions with | (OR).
mask = (data["winner"] == "Mumbai Indians") | (
    data["winner"] == "Chennai Super Kings"
)
print(data[mask])

# Exclude rows matching a condition using ~.
mask = data["winner"] == "Mumbai Indians"
print(data[~mask])
