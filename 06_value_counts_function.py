# ============================================================
# VALUE_COUNTS FUNCTION
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# Count how often each team appears as a winner.
print(data["winner"].value_counts())

# Show the top five most frequent winners.
print(data["winner"].value_counts().head(5))

# Include missing values in the count.
print(data["winner"].value_counts(dropna=False))

# Convert counts into proportions.
print(data["winner"].value_counts(normalize=True))
