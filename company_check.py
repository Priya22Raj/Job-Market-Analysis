import pandas as pd

df = pd.read_csv("data/Salary_Analysis.csv")

companies = [
    "Alaka`ina Foundation Family of Companies",
    "Aptive",
    "Creative Circle",
    "Roche",
    "Sharpedge Solutions Inc"
]

df["Company Name"] = df["Company Name"].str.split("\n").str[0].str.strip()

for company in companies:
    rows = df[df["Company Name"] == company]
    print("\nCompany:", company)
    print("Number of postings:", len(rows))
    print(rows[["Salary Estimate", "avg_salary"]])