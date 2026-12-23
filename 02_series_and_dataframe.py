# ============================================================
# SERIES AND DATAFRAME
# ============================================================
import pandas as pd

# A Series is a one-dimensional labeled array.
marks = pd.Series([78, 85, 92, 66], name="Marks")
print("Series:")
print(marks)

# A DataFrame is a two-dimensional table.
students = {
    "Name": ["Ali", "Sara", "Ahmed", "Ayesha"],
    "Age": [20, 19, 21, 20],
    "Marks": [78, 85, 92, 66]
}
df = pd.DataFrame(students)

print("\nDataFrame:")
print(df)

# Select one column (returns a Series).
print("\nMarks column:")
print(df["Marks"])

# Select multiple columns (returns a DataFrame).
print("\nName and Marks:")
print(df[["Name", "Marks"]])
