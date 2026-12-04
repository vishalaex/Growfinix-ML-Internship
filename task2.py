
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset from Task 1
df = pd.read_csv("cleaned_conveyor_data.csv")

# Display basic statistics
print("DATASET STATISTICS:")
print(df.describe())

# Count each risk category
print("\nRISK CATEGORY COUNTS:")
print(df["Risk"].value_counts())

# Graph 1: Temperature vs Vibration
plt.figure(figsize=(8, 5))
plt.scatter(df["Temperature"], df["Vibration"])

plt.title("Temperature vs Vibration")
plt.xlabel("Temperature (°C)")
plt.ylabel("Vibration (mm/s)")
plt.grid(True)

plt.tight_layout()
plt.savefig("temperature_vs_vibration.png")
plt.show()

print("\nGraph 1 saved successfully!")

# Graph 2: Risk Category Distribution

risk_counts = df["Risk"].value_counts()

plt.figure(figsize=(8, 5))

plt.bar(
    risk_counts.index,
    risk_counts.values,
    color=["orange", "green", "red"]
)

plt.title("Conveyor Belt Risk Distribution")
plt.xlabel("Risk Category")
plt.ylabel("Number of Records")

plt.tight_layout()
plt.savefig("risk_distribution.png")
plt.show()

print("Graph 2 saved successfully!")
