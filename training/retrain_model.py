with open("models/version.txt", "r") as f:
    version = int(f.read().strip())

version += 1

with open("models/version.txt", "w") as f:
    f.write(str(version))

print(f"New model version: {version}")
