# ============================================================
# DROP_DUPLICATES FUNCTION
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# Remove rows that are completely duplicated.
unique_data = data.drop_duplicates()
print("Original shape:", data.shape)
print("After removing duplicates:", unique_data.shape)

# Check duplicates using selected columns.
print(data.duplicated(subset=["id"]).sum())

# Keep the first row for each unique id.
unique_matches = data.drop_duplicates(subset=["id"], keep="first")

# keep="last" keeps the last occurrence.
# keep=False removes every row involved in a duplicate group.
