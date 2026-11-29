
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Load industry analysis
industry_count = pd.read_csv(
    "outputs/industry_job_count.csv"
)

industry_salary = pd.read_csv(
    "outputs/industry_salary.csv"
)

# Chart 1: Job postings by industry
industry_count = industry_count.sort_values(
    by="count"
)

plt.figure(figsize=(12, 7))

plt.barh(
    industry_count["Industry"],
    industry_count["count"]
)

plt.title("Top 10 Industries by Data Science Job Postings")
plt.xlabel("Number of Job Postings")
plt.ylabel("Industry")

plt.tight_layout()
plt.savefig("outputs/industry_job_postings.png")
plt.show()

# Chart 2: Average salary by industry
top_salary = industry_salary.head(10).sort_values(
    by="average_salary"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_salary["Industry"],
    top_salary["average_salary"]
)

plt.title("Top 10 Industries by Average Salary")
plt.xlabel("Average Salary (USD Thousands/Year)")
plt.ylabel("Industry")

plt.tight_layout()
plt.savefig("outputs/industry_average_salary.png")
plt.show()

print("Industry visualizations completed successfully!")
