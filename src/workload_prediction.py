import pandas as pd
import numpy as np

from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "dataset" / "historical_cloud_data.csv"
RESULT_PATH = BASE_DIR / "results"

RESULT_PATH.mkdir(exist_ok=True)

# Load historical dataset
df = pd.read_csv(DATA_PATH)

# Sort server observations by time
df = df.sort_values(["Server_ID", "Hour"])

# Predict the next hour's CPU usage
df["Next_Hour_CPU"] = (
    df.groupby("Server_ID")["CPU_Usage"].shift(-1)
)

df = df.dropna()

# Features used for prediction
features = [
    "CPU_Usage",
    "Memory_Usage",
    "Storage_Usage",
    "Network_Usage",
    "Hour"
]

X = df[features]
y = df["Next_Hour_CPU"]

# Time-based training and testing split
train_mask = df["Hour"] < 576

X_train = X[train_mask]
X_test = X[~train_mask]

y_train = y[train_mask]
y_test = y[~train_mask]

# Train machine learning model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Make predictions
predictions = model.predict(X_test)

# Compare with a simple persistence baseline
baseline_predictions = X_test["CPU_Usage"]

# Evaluate model
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

r2 = r2_score(y_test, predictions)

baseline_mae = mean_absolute_error(
    y_test,
    baseline_predictions
)

print("\nCLOUDSAGE WORKLOAD PREDICTION")
print("-----------------------------")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\nMODEL PERFORMANCE")
print("Mean Absolute Error:", round(mae, 2))
print("Root Mean Squared Error:", round(rmse, 2))
print("R2 Score:", round(r2, 3))

print("\nBASELINE COMPARISON")
print("Baseline MAE:", round(baseline_mae, 2))

# Save predictions
results = pd.DataFrame({
    "Server_ID": df.loc[X_test.index, "Server_ID"],
    "Hour": X_test["Hour"],
    "Actual_Next_Hour_CPU": y_test,
    "Predicted_Next_Hour_CPU": predictions,
    "Baseline_Prediction": baseline_predictions
})

results.to_csv(
    RESULT_PATH / "workload_predictions.csv",
    index=False
)

print("\nPredictions saved successfully!")