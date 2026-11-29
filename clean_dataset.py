
import pandas as pd

# Load original dataset
df = pd.read_csv("data/Uncleaned_DS_jobs.csv")

print("Original dataset shape:", df.shape)

# Replace -1 placeholders with missing values
for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].replace(-1, pd.NA)
    else:
        df[col] = df[col].replace("-1", pd.NA)

# Remove unnecessary index column
if "index" in df.columns:
    df = df.drop(columns=["index"])

# Check missing values after cleaning
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# Save cleaned dataset
df.to_csv("data/Cleaned_DS_Jobs_v2.csv", index=False)

print("\nCleaned dataset shape:", df.shape)
print("\nCleaned dataset saved successfully!")
