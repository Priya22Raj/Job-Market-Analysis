
import pandas as pd

# Load salary dataset
df = pd.read_csv("data/Salary_Analysis.csv")

print("AVAILABLE COLUMNS:")
print(df.columns.tolist())

# Remove missing salary records
df = df.dropna(subset=["avg_salary"])

# Average salary by actual job title
print("\n1. AVERAGE SALARY BY JOB TITLE")

job_salary = (
    df.groupby("Job Title")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
)

print(job_salary)

# Top 10 highest-paying job titles
print("\n2. TOP 10 HIGHEST-PAYING JOB TITLES")
print(job_salary.head(10))

# Count job postings
print("\n3. TOP 10 JOB TITLES BY POSTINGS")
print(df["Job Title"].value_counts().head(10))

# Save results
job_salary.to_csv("outputs/salary_by_job_title.csv")

print("\nSalary comparison completed!")
