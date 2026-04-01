import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Data.csv")

# Convert date column properly
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)

# Total spending by category
category_spending = df.groupby("Category")["Amount"].sum()

print("Spending by category:")
print(category_spending)

# Plot spending by category
plt.figure(figsize=(8,5))

category_spending.plot(kind="bar")

plt.title("Spending by Category")
plt.xlabel("Category")
plt.ylabel("Total Spending")

plt.xticks(rotation=30)  
plt.tight_layout()

plt.savefig("chart.png")
plt.show()

# Spending over time
daily_spending = df.groupby("Date")["Amount"].sum()

daily_spending.plot()
plt.title("Spending Over Time")
plt.xlabel("Date")
plt.ylabel("Amount")
plt.show()

print("\nHighest spending category:")
print(category_spending.idxmax(), category_spending.max())