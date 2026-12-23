# ============================================================
# PANDAS PLOT FUNCTION
# ============================================================
import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("matches.csv")

# Count matches won by each team.
winner_counts = data["winner"].value_counts()

# Create a bar chart.
winner_counts.plot(kind="bar", figsize=(12, 5))
plt.title("Matches Won by Each Team")
plt.xlabel("Team")
plt.ylabel("Number of Wins")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# Note: Install Matplotlib if needed:
# py -m pip install matplotlib
