
import pandas as pd

# Load dataset
df = pd.read_csv("data/Cleaned_DS_Jobs.csv")

# 1. Most common job titles
print("\n1. TOP 10 JOB TITLES")
print(df["job_simp"].value_counts().head(10))

# 2. Locations with the most jobs
print("\n2. TOP 10 JOB LOCATIONS")
print(df["job_state"].value_counts().head(10))

# 3. Most demanded technical skills
skill_columns = [
    "python", "excel", "hadoop",
    "spark", "aws", "tableau", "big_data"
]

skill_counts = df[skill_columns].sum().sort_values(ascending=False)

print("\n3. MOST DEMANDED SKILLS")
print(skill_counts)

# 4. Average salary
print("\n4. SALARY ANALYSIS")
print("Average salary:", df["avg_salary"].mean())
print("Highest average salary:", df["avg_salary"].max())
print("Lowest average salary:", df["avg_salary"].min())

# 5. Average salary by seniority
print("\n5. SALARY BY SENIORITY")
salary_by_seniority = (
    df[df["seniority"].str.lower() != "na"]
    .groupby("seniority")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_seniority)
