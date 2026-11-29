
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")
df = df.dropna(subset=["avg_salary"])

# Extract state from Location
df["job_state"] = df["Location"].str.split(",").str[-1].str.strip()

# 1. Job postings by state
print("\n1. TOP 10 STATES BY JOB POSTINGS")

state_jobs = df["job_state"].value_counts().head(10)
print(state_jobs)

# 2. Average salary by state
print("\n2. TOP 10 STATES BY AVERAGE SALARY")

state_salary = (
    df.groupby("job_state")["avg_salary"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

print(state_salary)

# Save results
state_jobs.to_csv("outputs/state_job_count.csv")
state_salary.to_csv("outputs/state_average_salary.csv")

print("\nLocation analysis completed successfully!")
