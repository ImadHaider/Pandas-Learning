# ============================================================
# FETCHING ROWS AND COLUMNS USING ILOC
# ============================================================
import pandas as pd

data = pd.read_csv("matches.csv")

# iloc uses integer positions.
# First row.
print(data.iloc[0])

# First five rows.
print(data.iloc[0:5])

# First row, first column.
print(data.iloc[0, 0])

# First five rows and first three columns.
print(data.iloc[0:5, 0:3])

# All rows and the first two columns.
print(data.iloc[:, 0:2])

# Selected rows by position.
print(data.iloc[[0, 2, 4]])
