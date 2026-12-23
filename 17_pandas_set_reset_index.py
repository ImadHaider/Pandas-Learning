# ============================================================
# SET_INDEX AND RESET_INDEX
# ============================================================
import pandas as pd

dev = pd.read_csv("deliveries.csv", encoding="latin1")

# set_index() makes a column the DataFrame index.
indexed = dev.set_index("match_id")
print(indexed.head())

# The original DataFrame remains unchanged above.
# Assign the result to make the change permanent.
dev = dev.set_index("match_id")
print(dev.head())

# reset_index() turns the index back into a regular column.
dev = dev.reset_index()
print(dev.head())

# Another temporary example.
temporary = dev.set_index("bowler")
print(temporary.head())
