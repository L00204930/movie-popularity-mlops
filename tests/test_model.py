threshold = 0.25

with open("models/metrics.txt", "r") as f:
    metrics = f.readlines()

r2_line = [line for line in metrics if line.startswith("R2=")][0]

r2 = float(r2_line.split("=")[1])

print(f"Current R2: {r2}")
print(f"Threshold: {threshold}")

if r2 < threshold:
    print("Model performance below threshold")
    raise Exception("Retraining Required")

print("Model performance acceptable")
