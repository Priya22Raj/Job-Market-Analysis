
import pandas as pd

# Load original dataset
df = pd.read_csv("data/Uncleaned_DS_jobs.csv")

# 1. Check -1 values in numeric columns
print("\n1. -1 VALUES IN NUMERIC COLUMNS")

for col in df.select_dtypes(include="number").columns:
    count = (df[col] == -1).sum()
    if count > 0:
        print(col, ":", count)

# 2. Check -1 values in text columns
print("\n2. -1 VALUES IN TEXT COLUMNS")

for col in df.select_dtypes(include="object", exclude=None).columns:
    count = (df[col].astype(str).str.strip() == "-1").sum()
    if count > 0:
        print(col, ":", count)

# 3. Check company founding years
print("\n3. FOUNDING YEAR VALUES")
print(df["Founded"].value_counts().head(10))

# 4. Check competitor information
print("\n4. COMPETITOR VALUES")
print(df["Competitors"].value_counts().head(10))

# 5. Check salary formats
print("\n5. SALARY ESTIMATES")
print(df["Salary Estimate"].head(10))
