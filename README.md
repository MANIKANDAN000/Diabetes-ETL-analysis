Diabetes Data Engineering + Analysis

This project performs full ETL, validation, exploratory data analysis (EDA), and risk analysis on the Diabetes Prediction Dataset. It is designed to help understand risk factors, clean and preprocess the dataset, and generate insights through plots, correlations, and risk group statistics.

📥 Dataset

Public Kaggle Dataset:
Diabetes Prediction Dataset

Format: CSV
Rows/Columns: ~ 768 rows, 10+ columns (adjustable)

📁 Project Structure
diabetes-analysis/
│
├── etl.py                  # Data validation, cleaning, encoding, splitting
├── analysis.py             # EDA, correlation, risk groups, plots
├── requirements.txt        # Python dependencies
│
├── data/
│   ├── raw/diabetes.csv           # Original dataset
│   ├── clean/clean_diabetes.csv   # Cleaned dataset
│   └── quarantine/bad_rows.csv    # Invalid rows
│
└── out/
    ├── plots/                     # Visualizations
    ├── correlation.json           # Pearson correlation data
    ├── risk_groups.csv            # Diabetes risk analysis
    └── multicollinearity.txt      # Warnings for highly correlated features

🧠 How It Works

Test B Workflow (ETL + Analysis):

Validate Schema

Ensure required columns exist (gender, age, hypertension, etc.)

Invalid rows → saved to data/quarantine/bad_rows.csv

Clean Data

Handle missing values

Fix incorrect types

Remove impossible values

Encode Columns

gender → 0/1

smoking_history → one-hot

Scale numeric features with z-score normalization

Stratified Split

Train/test split while keeping diabetes=1 and diabetes=0 balanced

Summary Statistics

Mean, Std, Min, Median, Max

Missing %

Correlation Analysis

Pearson correlation → saved to out/correlation.json

Risk Groups

Compute diabetes percentage for high-risk groups (elderly, obese, hypertensive, smokers, etc.) → saved to out/risk_groups.csv

Plots

Histograms, boxplots, bar charts

Saved in /out/plots/

Multicollinearity Check

Warn if two features correlate > 0.8 → saved to out/multicollinearity.txt

Flowchart of Test B:

Load Dataset
      │
      ▼
Validate Schema & Datatypes
      │
      ▼
Clean Data + Quarantine Bad Rows
      │
      ▼
Encode + Normalize
      │
      ▼
Stratified Train/Test Split
      │
      ▼
Summary Stats + Correlation
      │
      ▼
Risk Groups Calculation
      │
      ▼
Generate Plots & Save Outputs

🎯 How to Run Locally

Clone the repository:

git clone https://github.com/yourusername/diabetes-analysis.git
cd diabetes-analysis


Create a virtual environment:

python -m venv venv


Activate the environment:
Windows:

venv\Scripts\activate


Linux / macOS:

source venv/bin/activate


Install dependencies:

pip install -r requirements.txt


Run ETL and Analysis scripts:

python etl.py
python analysis.py


Check outputs:

/out/plots/ → visualizations

/out/correlation.json → correlation matrix

/out/risk_groups.csv → risk analysis

/out/multicollinearity.txt → multicollinearity warnings

🌐 Deployment

You can deploy this project to a lightweight Flask or Streamlit web app for interactive exploration:

Using Streamlit:

Install Streamlit:

pip install streamlit


Create app.py:

import streamlit as st
import pandas as pd

df = pd.read_csv("data/clean/clean_diabetes.csv")
st.title("Diabetes Analysis Dashboard")
st.dataframe(df.head())


Run the app:

streamlit run app.py


Deployment Platforms:

Streamlit Cloud

Heroku

AWS / GCP / Azure (for more advanced dashboards)

✅ Future Enhancements

Integrate machine learning models for diabetes prediction

Create interactive dashboards for visualization

Automate ETL pipeline for real-time data ingestion

📌 Author

Your Name – GitHub Profile

📜 License

This project is licensed under the MIT License – see the LICENSE
 file for details.
