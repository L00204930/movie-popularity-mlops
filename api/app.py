from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load(
    "models/movie_model.pkl"
)

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    features = [[
        data["Vote_Count"],
        data["Vote_Average"],
        data["Release_Year"]
    ]]

    prediction = model.predict(features)[0]

    return jsonify(
        {"predicted_popularity": float(prediction)}
    )

@app.route("/")
def home():
    return "Movie Popularity Prediction API"

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000
    )
