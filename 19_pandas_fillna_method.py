# ============================================================
# FILLNA METHOD
# ============================================================
import pandas as pd

dev = pd.read_csv("deliveries.csv", encoding="latin1")

# Count missing values before filling.
print(dev.isnull().sum())

# Replace all missing values with zero (temporary result).
filled_data = dev.fillna(0)

# Fill missing values in one column (temporary result).
dismissal_column = dev["player_dismissed"].fillna("Not Out")

# Permanently update one column using assignment.
dev["player_dismissed"] = dev["player_dismissed"].fillna("Not Out")

# Count remaining missing values in one column.
print(dev["player_dismissed"].isnull().sum())

# Show only columns that still contain missing values.
missing_counts = dev.isnull().sum()
print(missing_counts[missing_counts > 0])

# Note:
# In Pandas 3.x, avoid relying on inplace=True for a Series
# selected from a DataFrame. Use assignment as shown above.
#
# dropna() removes missing data.
# fillna() replaces missing data.
