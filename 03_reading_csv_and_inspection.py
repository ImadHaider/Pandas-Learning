# ============================================================
# READING CSV AND DATA INSPECTION
# ============================================================
import pandas as pd

# Update the file path if your CSV is stored elsewhere.
data = pd.read_csv("matches.csv")

# Display the first and last rows.
print(data.head())
print(data.tail())

# Dataset dimensions: (number of rows, number of columns).
print("Shape:", data.shape)

# Column names.
print("Columns:", data.columns)

# Data types and non-null counts.
data.info()

# Statistical summary of numeric columns.
print(data.describe())

# Number of missing values in each column.
print(data.isnull().sum())
