import pandas as pd

print("Loading dataset...")

df = pd.read_csv("data/Top Movies dataset.csv")

print("Initial rows:", len(df))

# Remove missing popularity values

df = df.dropna(subset=["Popularity"])

# Convert release date

df["Release_Date"] = pd.to_datetime(
    df["Release_Date"],
    dayfirst=True,
    errors="coerce"
)

# Create release year

df["Release_Year"] = df["Release_Date"].dt.year

# Remove malformed language records

df = df[
    ~df["Original_Language"]
    .astype(str)
    .str.contains("http", na=False)
]

# Merge cn -> zh

df["Original_Language"] = (
    df["Original_Language"]
    .replace({"cn": "zh"})
)

# Save cleaned file

df.to_csv(
    "data/processed_movies.csv",
    index=False
)

print("Processed rows:", len(df))
print("Preprocessing complete")
