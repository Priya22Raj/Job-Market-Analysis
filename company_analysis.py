

import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")

# Clean company names
df["Company Name"] = (
    df["Company Name"]
    .str.split("\n")
    .str[0]
    .str.strip()
)

# Remove records without salary
df = df.dropna(subset=["avg_salary"])

# Calculate salary and posting count
company_analysis = (
    df.groupby("Company Name")
    .agg(
        average_salary=("avg_salary", "mean"),
        job_postings=("avg_salary", "count")
    )
)

# Keep companies with at least 2 postings
reliable_companies = (
    company_analysis[
        company_analysis["job_postings"] >= 2
    ]
    .sort_values("average_salary", ascending=False)
)

print("\nTOP 10 COMPANIES BY AVERAGE SALARY")
print(reliable_companies.head(10))

# Save results
reliable_companies.to_csv(
    "outputs/reliable_company_salary.csv"
)

print("\nReliable company analysis completed!")
