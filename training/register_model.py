import mlflow
import mlflow.sklearn
import joblib

model = joblib.load(
    "models/movie_model.pkl"
)

with mlflow.start_run():

    mlflow.log_param(
        "model_type",
        "LinearRegression"
    )

    mlflow.log_artifact(
        "models/metrics.txt"
    )

    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="movie_model"
    )

print("Model registered successfully")
