# ============================================================
# DROPNA METHOD
# ============================================================
import pandas as pd

dev = pd.read_csv("deliveries.csv", encoding="latin1")

# Remove rows containing at least one missing value.
without_missing_rows = dev.dropna()

# Remove rows only when every value in the row is missing.
without_all_missing_rows = dev.dropna(how="all")

# axis=1 removes columns containing missing values.
without_missing_columns = dev.dropna(axis=1, how="any")

# Remove rows with missing values in a particular column.
dismissal_rows = dev.dropna(subset=["player_dismissed"])

# Permanently update the DataFrame by assignment.
dev = dev.dropna()

# Important:
# dropna() can remove many records. Inspect missing values and
# the resulting shape before deciding to remove rows permanently.
print("Shape after dropna:", dev.shape)
