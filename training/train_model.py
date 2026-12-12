import pandas as pd
import joblib
import math

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_squared_error,
    mean_absolute_error,
    r2_score
)

print("Loading processed dataset...")

df = pd.read_csv("data/processed_movies.csv")

# Create log popularity

df["Log_Popularity"] = (
    df["Popularity"] + 1
).apply(lambda x: __import__("math").log(x))

# Select features

features = [
    "Vote_Count",
    "Vote_Average",
    "Release_Year"
]

X = df[features]

y = df["Log_Popularity"]

# Train/Test Split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Training model...")

model = LinearRegression()

model.fit(X_train, y_train)

# Predict

predictions = model.predict(X_test)

# Metrics

mse = mean_squared_error(
    y_test,
    predictions
)

rmse = math.sqrt(mse)

mae = mean_absolute_error(
    y_test,
    predictions
)

r2 = r2_score(
    y_test,
    predictions
)

print(f"RMSE: {rmse}")
print(f"MAE: {mae}")
print(f"R2: {r2}")


# Read current model version

with open("models/version.txt", "r") as f:
    version = int(f.read().strip())

# Save latest model

joblib.dump(
    model,
    "models/movie_model.pkl"
)

# Save versioned model

joblib.dump(
    model,
    f"models/versions/movie_model_v{version}.pkl"
)

print(f"Saved model version v{version}")

# Save metrics
with open(
    "models/metrics.txt",
    "w"
) as f:
    f.write(f"RMSE={rmse}\n")
    f.write(f"MAE={mae}\n")
    f.write(f"R2={r2}\n")

print("Model saved")
