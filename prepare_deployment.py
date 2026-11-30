import pandas as pd
import re

# Load the dataset
df = pd.read_csv("data/Salary_Analysis.csv")

# Technical skills
skills = [
    "Python",
    "SQL",
    "Excel",
    "Machine Learning",
    "Deep Learning",
    "Tableau",
    "Power BI",
    "AWS",
    "Spark",
    "Hadoop",
    "TensorFlow",
    "PyTorch",
    "Java",
    "C++"
]

# Extract skill indicators
descriptions = df["Job Description"].fillna("")

for skill in skills:

    pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

    df[skill] = descriptions.str.contains(
        pattern,
        case=False,
        regex=True
    ).astype(int)

# Select required columns
columns = [
    "Job Title",
    "Company Name",
    "Industry",
    "Location",
    "min_salary",
    "max_salary",
    "avg_salary"
] + skills

deployment_df = df[columns].copy()

# Save deployment dataset
deployment_df.to_csv(
    "data/Deployment_Data.csv",
    index=False
)

print("Deployment dataset created successfully!")

print("\nOriginal dataset shape:")
print(df.shape)

print("\nDeployment dataset shape:")
print(deployment_df.shape)

print("\nFirst 5 records:")
print(deployment_df.head())