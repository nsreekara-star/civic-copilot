import pandas as pd

# Load CSV
df = pd.read_csv("data/raw/311_2024_sample.csv")

print("Total rows:", len(df))
print("\nColumns:")
print(df.columns)

# Convert timestamp columns (milliseconds → readable date)
timestamp_cols = ["CreatedDate", "StatusDate", "DueDate", "CloseDate"]

for col in timestamp_cols:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], unit="ms", errors="coerce")

# Create combined text column for retrieval
df["combined_text"] = (
    "Service Type: " + df["SRType"].astype(str) + ". " +
    "Status: " + df["SRStatus"].astype(str) + ". " +
    "Agency: " + df["Agency"].astype(str) + ". " +
    "Address: " + df["Address"].astype(str) + ". " +
    "Neighborhood: " + df["Neighborhood"].astype(str) + ". " +
    "Outcome: " + df["Outcome"].astype(str)
)

# Save cleaned file
df.to_csv("data/processed/cleaned_311.csv", index=False)

print("\nData cleaned and saved to data/processed/cleaned_311.csv")
