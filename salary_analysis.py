
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/Cleaned_DS_Jobs_v2.csv")

# Remove Glassdoor text and dollar signs
salary = (
    df["Salary Estimate"]
    .str.replace("(Glassdoor est.)", "", regex=False)
    .str.replace("$", "", regex=False)
    .str.replace("K", "", regex=False)
    .str.strip()
)

# Extract minimum and maximum salary
df["min_salary"] = pd.to_numeric(
    salary.str.extract(r"(\d+)-")[0],
    errors="coerce"
)

df["max_salary"] = pd.to_numeric(
    salary.str.extract(r"-(\d+)")[0],
    errors="coerce"
)

# Calculate average salary
df["avg_salary"] = (
    df["min_salary"] + df["max_salary"]
) / 2

# Display results
print("\nSALARY DATA:")
print(df[["Salary Estimate", "min_salary",
          "max_salary", "avg_salary"]].head(10))

print("\nAVERAGE SALARY:", df["avg_salary"].mean())
print("HIGHEST SALARY:", df["max_salary"].max())
print("LOWEST SALARY:", df["min_salary"].min())

# Save salary analysis dataset
df.to_csv("data/Salary_Analysis.csv", index=False)

print("\nSalary analysis file saved successfully!")
