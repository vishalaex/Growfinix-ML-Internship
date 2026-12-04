
import pandas as pd
from sklearn.model_selection import train_test_split

# Step 1: Load cleaned dataset
df = pd.read_csv("cleaned_conveyor_data.csv")

print("DATASET LOADED SUCCESSFULLY!")
print(df.head())

# Step 2: Select input features
X = df[["Temperature", "Vibration", "Load", "Speed"]]

# Step 3: Select target output
y = df["Risk"]

# Step 4: Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nDATA SPLIT COMPLETED!")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# Step 5: Import Random Forest algorithm
from sklearn.ensemble import RandomForestClassifier

# Step 6: Create ML model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 7: Train the model
model.fit(X_train, y_train)

print("\nMODEL TRAINING COMPLETED!")

# Step 8: Predict risk on testing data
predictions = model.predict(X_test)

print("\nACTUAL RISK:")
print(y_test.to_list())

print("\nPREDICTED RISK:")
print(predictions.tolist())

# Step 9: Save trained ML model
import joblib

joblib.dump(model, "conveyor_model.pkl")

print("\nMODEL SAVED SUCCESSFULLY!")

# Step 10: Predict new sensor readings
new_data = pd.DataFrame([{
    "Temperature": 65,
    "Vibration": 4.2,
    "Load": 240,
    "Speed": 1.8
}])

new_prediction = model.predict(new_data)

print("\nNEW SENSOR READINGS:")
print(new_data)

print("\nPREDICTED RISK CATEGORY:")
print(new_prediction[0])

