
import pandas as pd
import os

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("data/Salary_Analysis.csv")

print("\n========== JOB MARKET ANALYSIS SUMMARY ==========")

# Dataset information
print("\n1. DATASET OVERVIEW")
print("Total job postings:", len(df))
print("Total companies:", df["Company Name"].nunique())
print("Total industries:", df["Industry"].nunique())

# Salary information
print("\n2. SALARY OVERVIEW")
print("Average salary: $", round(df["avg_salary"].mean(), 2), "K")
print("Highest average salary: $", round(df["avg_salary"].max(), 2), "K")
print("Lowest minimum salary: $", round(df["min_salary"].min(), 2), "K")

# Most common job titles
print("\n3. TOP 5 JOB TITLES")
print(df["Job Title"].value_counts().head(5))

# Most common industries
print("\n4. TOP 5 INDUSTRIES")
print(df["Industry"].value_counts().head(5))

# Most common locations
print("\n5. TOP 5 LOCATIONS")
print(df["Location"].value_counts().head(5))

print("\n========== ANALYSIS COMPLETED ==========")
