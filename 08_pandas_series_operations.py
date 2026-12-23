# ============================================================
# PANDAS SERIES OPERATIONS
# ============================================================
import pandas as pd

marks = pd.Series([78, 85, 92, 66, 74])

# Basic calculations.
print("Sum:", marks.sum())
print("Mean:", marks.mean())
print("Maximum:", marks.max())
print("Minimum:", marks.min())
print("Count:", marks.count())

# Arithmetic operations.
print("Add 5:", marks + 5)
print("Subtract 5:", marks - 5)
print("Multiply by 2:", marks * 2)

# Comparison returns Boolean values.
print("Marks above 80:")
print(marks[marks > 80])
