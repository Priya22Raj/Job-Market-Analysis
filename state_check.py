
import pandas as pd

df = pd.read_csv("data/Salary_Analysis.csv")

df = df.dropna(subset=["avg_salary"])

df["job_state"] = (
    df["Location"].str.split(",").str[-1].str.strip()
)

state_analysis = (
    df.groupby("job_state")
    .agg(
        average_salary=("avg_salary", "mean"),
        job_postings=("avg_salary", "count")
    )
    .sort_values("average_salary", ascending=False)
)

print("\nTOP 10 STATES BY AVERAGE SALARY")
print(state_analysis.head(10))

print("\nSTATES WITH AT LEAST 5 JOB POSTINGS")
reliable_states = state_analysis[
    state_analysis["job_postings"] >= 5
]

print(
    reliable_states.sort_values(
        "average_salary", ascending=False
    ).head(10)
)

reliable_states.to_csv(
    "outputs/reliable_state_salary.csv"
)

print("\nState reliability analysis completed!")
