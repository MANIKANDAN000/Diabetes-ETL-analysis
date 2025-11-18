import os, json
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

DATA = "cleaned/diabetes_clean.csv"
OUTPLOTS = "out/plots"
os.makedirs(OUTPLOTS, exist_ok=True)

df = pd.read_csv(DATA)

# 1) Summary statistics
numeric_cols = ['age','bmi','HbA1c_level','blood_glucose_level']
summary = []
for c in numeric_cols:
    col = df[c].dropna()
    summary.append({
        "Feature": c,
        "Mean": float(col.mean()),
        "Std": float(col.std()),
        "Min": float(col.min()),
        "Median": float(col.median()),
        "Max": float(col.max()),
        "% Missing": float(df[c].isnull().mean()*100)
    })
summary_df = pd.DataFrame(summary)
print("Summary statistics:")
print(summary_df.to_string(index=False))

# counts
gender_counts = df['gender'].value_counts().to_dict()
smoking_counts = df['smoking_history'].value_counts().to_dict()
diabetes_prev = df['diabetes'].mean()*100
print("Gender counts:", gender_counts)
print("Smoking counts:", smoking_counts)
print("Diabetes prevalence %:", diabetes_prev)

# 2) Correlation with diabetes (Pearson)
corrs = {}
for c in numeric_cols:
    corrs[c] = float(df[c].corr(df['diabetes']))
corrs_sorted = dict(sorted(corrs.items(), key=lambda kv: abs(kv[1]), reverse=True))
with open("correlation.json","w") as f:
    json.dump(corrs_sorted, f, indent=2)
print("Saved correlation.json")

# optional heatmap
corr_matrix = df[numeric_cols].corr()
plt.figure(figsize=(6,5))
sns.heatmap(corr_matrix, annot=True)
plt.tight_layout()
plt.savefig(os.path.join(OUTPLOTS,"numeric_corr_heatmap.png"))
plt.close()

# 3) Risk groups
groups = []
def add_group(name, condition):
    sub = df.query(condition)
    n = len(sub)
    if n==0: prevalence = None
    else: prevalence = float(sub['diabetes'].mean()*100)
    groups.append({"Cohort":name, "Condition":condition, "N": n, "Diabetes %": prevalence})

add_group("Elderly", "age >= 60")
add_group("Overweight", "bmi >= 30")
add_group("Hypertension", "hypertension == 1")
add_group("Heart Disease", "heart_disease == 1")
add_group("High Glucose", "blood_glucose_level >= 180")
add_group("Smokers", "smoking_history in ['current','ever','former','former'] or smoking_history.str.contains('former')",)  # handled below

# handle smokers properly
smokers_df = df[df['smoking_history'].str.lower().isin(['current','ever','former'])]
groups.append({"Cohort":"Smokers","Condition":"smoking_history in {current, ever, former}","N":len(smokers_df),"Diabetes %": float(smokers_df['diabetes'].mean()*100)})

pd.DataFrame(groups).to_csv("risk_groups.csv", index=False)
print("Saved risk_groups.csv")

# 4) plots: histograms & boxplots
for c in numeric_cols:
    plt.figure()
    sns.histplot(df[c].dropna(), kde=True)
    plt.title(f"Histogram of {c}")
    plt.savefig(os.path.join(OUTPLOTS, f"hist_{c}.png"))
    plt.close()

    plt.figure(figsize=(6,4))
    sns.boxplot(x=df['diabetes'], y=df[c])
    plt.title(f"Boxplot of {c} by diabetes")
    plt.savefig(os.path.join(OUTPLOTS, f"box_{c}_by_diabetes.png"))
    plt.close()

# smoking vs diabetes bar chart
smoking_tab = df.groupby('smoking_history')['diabetes'].mean().sort_values(ascending=False)
plt.figure(figsize=(8,4))
sns.barplot(x=smoking_tab.index, y=smoking_tab.values)
plt.title("Smoking history vs diabetes prevalence")
plt.ylabel("Diabetes prevalence")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(os.path.join(OUTPLOTS,"smoking_vs_diabetes.png"))
plt.close()

# 5) Multicollinearity check
corr_matrix = df[numeric_cols].corr()
high_corrs = []
for i in range(len(numeric_cols)):
    for j in range(i+1,len(numeric_cols)):
        a = numeric_cols[i]; b = numeric_cols[j]
        r = corr_matrix.loc[a,b]
        if abs(r) > 0.8:
            high_corrs.append((a,b,r))
with open("multicollinearity.txt","w") as f:
    if high_corrs:
        for a,b,r in high_corrs:
            f.write(f"⚠️ High correlation detected between {a} and {b} (r={r:.2f})\n")
    else:
        f.write("No high correlation > 0.8 detected among numeric predictors.\n")

print("Saved multicollinearity.txt and plots to out/plots/")
