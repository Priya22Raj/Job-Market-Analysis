
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")

# Remove records with missing industry
df = df.dropna(subset=["Industry"])

# Remove placeholder values
df = df[df["Industry"] != "-1"]

# 1. Top industries by job postings
print("\n1. TOP 10 INDUSTRIES BY JOB POSTINGS")

industry_count = (
    df["Industry"]
    .value_counts()
    .head(10)
)

print(industry_count)

# 2. Average salary by industry
print("\n2. TOP 10 INDUSTRIES BY AVERAGE SALARY")

industry_salary = (
    df.dropna(subset=["avg_salary"])
    .groupby("Industry")
    .agg(
        average_salary=("avg_salary", "mean"),
        job_postings=("avg_salary", "count")
    )
)

# Keep industries with at least 5 postings
reliable_industries = (
    industry_salary[
        industry_salary["job_postings"] >= 5
    ]
    .sort_values(
        by="average_salary",
        ascending=False
    )
)

print(reliable_industries.head(10))

# Save results
industry_count.to_csv(
    "outputs/industry_job_count.csv"
)

reliable_industries.to_csv(
    "outputs/industry_salary.csv"
)

print("\nIndustry analysis completed successfully!")
