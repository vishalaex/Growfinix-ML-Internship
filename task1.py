
import pandas as pd

# Step 1: Load dataset
df = pd.read_csv("conveyor_data.csv")

print("ORIGINAL DATASET:")
print(df)

# Step 2: Check missing values
print("\nMISSING VALUES BEFORE CLEANING:")
print(df.isnull().sum())

# Step 3: Check duplicates
print("\nDUPLICATES BEFORE CLEANING:")
print(df.duplicated().sum())

# Step 4: Remove duplicate rows
df = df.drop_duplicates()

# Step 5: Fill missing values with median
df["Vibration"] = df["Vibration"].fillna(df["Vibration"].median())
df["Load"] = df["Load"].fillna(df["Load"].median())

# Step 6: Check cleaned dataset
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

print("\nDUPLICATES AFTER CLEANING:")
print(df.duplicated().sum())

# Step 7: Save cleaned dataset
df.to_csv("cleaned_conveyor_data.csv", index=False)

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
print("Cleaned dataset saved.")

# Step 8: Verify cleaned dataset
cleaned_df = pd.read_csv("cleaned_conveyor_data.csv")

print("\nFINAL DATASET SUMMARY:")
print(cleaned_df.describe())

print("\nTOTAL ROWS:", len(cleaned_df))
print("TOTAL COLUMNS:", len(cleaned_df.columns))
print("RISK CATEGORIES:")
print(cleaned_df["Risk"].value_counts())
