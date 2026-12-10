Movie Popularity MLOps Strategy
Objective
Predict movie popularity using machine learning and automate the model lifecycle using GitHub Actions, Docker, Kubernetes, Argo CD and MLflow.

Pipeline
Data Acquisition ↓ Preprocessing ↓ Model Training ↓ Model Testing ↓ Model Registry (MLflow) ↓ Docker Build ↓ Docker Hub ↓ Continuous Delivery (Argo CD) ↓ Testing Namespace ↓ Production Namespace ↓ Continuous Training / Retraining

Branch Strategy
test production main

Model Performance Threshold
Current Test R² = 0.26

Threshold = 0.25

If Test R² < 0.25

→ trigger retraining workflow

Retraining Strategy
Monitor model performance
Compare against threshold
Retrain using latest dataset
Register new model version in MLflow
Redeploy through Argo CD
