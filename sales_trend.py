# Sales Trend Visualization
# Intern: Ayush raj

import pandas as pd
import matplotlib.pyplot as plt

# Read the CSV file
data = pd.read_csv("sales_data.csv")

# Display the data
print(data)

# Create the graph
plt.plot(data["Month"], data["Sales"], marker="o")

# Title and labels
plt.title("Sales Trend Visualization")
plt.xlabel("Month")
plt.ylabel("Sales")

# Save graph as image
plt.savefig("sales_chart.png")

# Show graph
plt.show()