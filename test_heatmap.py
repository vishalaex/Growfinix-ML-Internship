
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned conveyor dataset
df = pd.read_csv("cleaned_conveyor_data.csv")

# Select sensor readings
sensors = df[["Temperature", "Vibration", "Load", "Speed"]]

# Calculate correlation
correlation = sensors.corr()

# Create heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(correlation, annot=True, cmap="coolwarm",
            vmin=-1, vmax=1)

plt.title("Conveyor Sensor Correlation Heatmap")
plt.tight_layout()

# Save graph
plt.savefig("sensor_correlation.png")

print("Heatmap saved successfully!")

# Display graph
plt.show()
