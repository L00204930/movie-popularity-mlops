# movie-popularity-mlops
MLOps pipeline for movie popularity prediction including model training, testing, deployment, continuous delivery and retraining.

# Movie Popularity MLOps Pipeline
## Project Overview
This project predicts movie popularity using machine learning and demonstrates a complete end-to-end MLOps pipeline.

The objective is to automate the full machine learning lifecycle, including:

Data Acquisition and Preprocessing
Model Training
Model Testing
Model Registry
Continuous Integration
Continuous Delivery
Continuous Training
Kubernetes Deployment
GitOps Deployment using Argo CD
## Business Problem
Movie popularity is an important indicator for streaming platforms, production companies and distributors.

This project predicts movie popularity using:

Vote Count
Vote Average
Release Year
The model generates a predicted popularity score which can be used to estimate audience engagement and potential movie success.

## Project Architecture
Dataset ↓ Preprocessing ↓ Training ↓ Testing ↓ Threshold Evaluation ↓ Model Versioning ↓ MLflow Model Registry ↓ Flask API ↓ Docker ↓ Docker Hub ↓ GitHub Actions ↓ Argo CD ↓ Testing Namespace ↓ Production Namespace

Repository Structure
movie-popularity-mlops/

api/
data/
docs/
k8s/
mlruns/
models/
tests/
training/
.github/workflows/
## Data Acquisition and Preprocessing
The preprocessing workflow:

Loads the Top Movies dataset
Removes missing records
Removes malformed records
Standardises language categories
Creates the Release_Year feature
Produces a cleaned dataset
Output:

processed_movies.csv
## Model Training
The training workflow:

Loads the processed dataset
Creates a train/test split
Trains a Linear Regression model
Generates evaluation metrics
Metrics generated:

RMSE
MAE
R²
Output:

movie_model.pkl
## Model Testing
Model performance is evaluated automatically after training.

Current evaluation metrics:

RMSE = 0.618
MAE  = 0.425
R²   = 0.223
## Drift Detection
The project implements threshold-based monitoring.

Threshold:

R² = 0.25
If:

R² < 0.25
then:

Retraining Required
This simulates model drift detection.

## Continuous Training
The retraining strategy performs:

Model evaluation
Threshold comparison
Retraining trigger
Model version creation
Model registration
## Model Versioning
Every retraining cycle creates a new versioned model artefact.

Examples:

movie_model_v1.pkl
movie_model_v2.pkl
Benefits:

Traceability
Rollback capability
Performance comparison
Governance
## MLflow Model Registry
MLflow is used as the model registry.

The registry stores:

Model metadata
Model metrics
Model artefacts
Model versions
Directory:

mlruns/
## Continuous Integration
GitHub Actions workflow:

train.yaml
Responsibilities:

Preprocessing
Training
Model Registration
## Continuous Delivery
GitHub Actions workflow:

deploy.yaml
Responsibilities:

Build Docker image
Push Docker image to Docker Hub
Image:

madelinev/movie-popularity-api:latest
## Flask API
The trained model is deployed as a REST API.

Endpoint:

POST /predict
Input:

{
  "Vote_Count": 5000,
  "Vote_Average": 8.0,
  "Release_Year": 2024
}
Output:

{
  "predicted_popularity": 3.92
}
## Kubernetes Deployment
The application is deployed using:

deployment.yaml
service.yaml
Location:

k8s/
## Argo CD Deployment
Argo CD manages application deployment using GitOps principles.

Namespaces:

testing
production
Applications:

movie-popularity-testing
movie-popularity-production
Deployment status:

Healthy
Synced
## Technologies Used
Python
Pandas
Scikit-Learn
MLflow
Flask
Docker
Docker Hub
GitHub Actions
Kubernetes
Argo CD
## Author
Madeline Villasante

Movie Popularity MLOps Pipeline
