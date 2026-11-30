# Data Science Job Market Analysis

## Live Dashboard

Explore the interactive Data Science Job Market Analysis dashboard:

[Launch Live Dashboard](https://priya-job-market-analysis.streamlit.app)

The dashboard allows users to explore job demand, salary estimates,
technical skills, industries, and locations using interactive filters.

## Project Overview

An end-to-end Data Science project that analyzes historical
US Glassdoor job postings to identify employment patterns,
salary estimates, in-demand technical skills, leading
industries, and job locations.

## Project Objectives

- Analyze data science job opportunities.
- Identify frequently mentioned technical skills.
- Compare estimated salaries across job roles.
- Analyze industry-wise and location-wise job demand.
- Develop an interactive dashboard.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Regular Expressions
- VS Code

## Dataset Overview

- Total job postings: 672
- Total companies: 432
- Total industries: 57
- Source: Historical Glassdoor job postings
- Salary currency: USD

## Dataset Source and License

- Platform: Kaggle
- Dataset: Data Science Job Postings
- Original Data Source: Glassdoor
- Dataset ID: 1201000
- Listed License: CC0 (Public Domain)
- https://creativecommons.org/publicdomain/zero/1.0/

The dataset has been cleaned and processed for
educational and portfolio purposes.

## Project Workflow

1. Dataset collection
2. Data exploration
3. Data cleaning and preprocessing
4. Exploratory data analysis
5. Salary analysis
6. Company analysis
7. Location analysis
8. Technical skills analysis
9. Experience-level analysis
10. Industry analysis
11. Data visualization
12. Interactive dashboard development

## Key Findings

| Metric | Result |
|---|---|
| Most common job title | Data Scientist |
| Data Scientist postings | 337 |
| Leading industry | Biotech & Pharmaceuticals |
| Leading industry postings | 66 |
| Leading location | San Francisco, CA |
| Leading location postings | 69 |
| Average estimated annual salary | $123,660 |
| Most mentioned technical skill | Python |
| Python mentions | 72.77% |

## Dashboard Features

- Interactive job title filters
- Industry filters
- Location filters
- Dynamic KPI metrics
- Salary comparison charts
- Technical skill demand analysis
- Interactive Plotly visualizations
- Filtered job records
- Dynamic market insights
- Career recommendations

## How to Run the Project

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn plotly streamlit
```

Launch the dashboard:

```bash
python -m streamlit run dashboard.py
```

Open the dashboard at:

http://localhost:8501

## Project Limitations

- The dataset contains historical US job postings.
- Salary values are estimates, not actual compensation.
- Technical skills are identified using keyword matching.
- Some job categories have limited observations.
- Results do not represent current global job market conditions.

## Conclusion

This project demonstrates practical skills in data cleaning,
exploratory data analysis, data visualization, business insight
generation, and interactive dashboard development.
