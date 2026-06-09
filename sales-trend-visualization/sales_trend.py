import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales_data.csv")

# Plot graph
plt.plot(data["Month"], data["Sales"], marker='o')

# Titles and labels
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

# Save output image
plt.savefig("output.png")

# Show graph
plt.show()