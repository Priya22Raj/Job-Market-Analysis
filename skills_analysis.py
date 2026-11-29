

import pandas as pd
import os

# Create output folder
os.makedirs("outputs", exist_ok=True)

# Load dataset
df = pd.read_csv("data/Salary_Analysis.csv")

# Define skill patterns
skill_patterns = {
    "Python": r"\bPython\b",
    "SQL": r"\bSQL\b",
    "Excel": r"\bExcel\b",
    "AWS": r"\bAWS\b",
    "Spark": r"\bSpark\b",
    "Hadoop": r"\bHadoop\b",
    "Tableau": r"\bTableau\b",
    "Power BI": r"\bPower BI\b",
    "Machine Learning": r"\bMachine Learning\b",
    "Deep Learning": r"\bDeep Learning\b",
    "TensorFlow": r"\bTensorFlow\b",
    "PyTorch": r"\bPyTorch\b",
    "R": r"\bR\b",
    "Java": r"\bJava\b",
    "C++": r"\bC\+\+"
}

# Count skills
skill_counts = {}

for skill, pattern in skill_patterns.items():

    count = df["Job Description"].str.contains(
        pattern,
        case=False,
        na=False,
        regex=True
    ).sum()

    skill_counts[skill] = count

# Create analysis DataFrame
skill_analysis = pd.DataFrame(
    list(skill_counts.items()),
    columns=["Skill", "Job_Count"]
)

# Calculate percentages
skill_analysis["Percentage"] = (
    skill_analysis["Job_Count"] / len(df) * 100
).round(2)

# Sort results
skill_analysis = skill_analysis.sort_values(
    by="Job_Count",
    ascending=False
)

# Display results
print("\nMOST DEMANDED TECHNICAL SKILLS")
print(skill_analysis)

# Save results
skill_analysis.to_csv(
    "outputs/skill_demand.csv",
    index=False
)

print("\nSkill analysis completed successfully!")
