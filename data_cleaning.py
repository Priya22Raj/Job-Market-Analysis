
import pandas as pd

# Load uncleaned dataset
df = pd.read_csv("data/Uncleaned_DS_jobs.csv")

# 1. Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# 2. Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# 3. Check dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# 4. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 6. Check column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())
