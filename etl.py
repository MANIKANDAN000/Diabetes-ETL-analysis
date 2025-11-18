import os, json
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from jsonschema import validate, ValidationError

DATA_IN = "data/diabetes_prediction_dataset.csv"
OUT_DIR = "cleaned"
QUARANTINE = "quarantine"
os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(QUARANTINE, exist_ok=True)

# Schema definition
schema = {
    "type":"object",
    "properties":{
        "gender":{"type":"string"},
        "age":{"type":["number","integer"]},
        "hypertension":{"type":["integer","number"]},
        "heart_disease":{"type":["integer","number"]},
        "smoking_history":{"type":"string"},
        "bmi":{"type":["number","null"]},
        "HbA1c_level":{"type":["number","null"]},
        "blood_glucose_level":{"type":["number","null"]},
        "diabetes":{"type":["integer","number"]}
    },
    "required":["gender","age","hypertension","heart_disease","smoking_history","bmi","HbA1c_level","blood_glucose_level","diabetes"]
}

df = pd.read_csv(DATA_IN)
print("Loaded:", df.shape)

# Row-wise schema validation — quarantine bad rows
bad_rows = []
good_rows = []
for idx, row in df.iterrows():
    try:
        validate(instance=row.dropna().to_dict(), schema=schema)
        good_rows.append(row)
    except ValidationError as e:
        bad_rows.append(row)

if bad_rows:
    pd.DataFrame(bad_rows).to_csv(os.path.join(QUARANTINE,"quarantined_rows.csv"), index=False)

df = pd.DataFrame(good_rows)
print("After schema filter:", df.shape)

# Cleaning: sensible ranges
def clean_numeric(col, min_val=None, max_val=None):
    col = pd.to_numeric(col, errors='coerce')
    if min_val is not None: col.loc[col < min_val] = np.nan
    if max_val is not None: col.loc[col > max_val] = np.nan
    return col

df['age'] = clean_numeric(df['age'], 0, 120)
df['bmi'] = clean_numeric(df['bmi'], 8, 80)
df['HbA1c_level'] = clean_numeric(df['HbA1c_level'], 2.0, 20.0)
df['blood_glucose_level'] = clean_numeric(df['blood_glucose_level'], 30, 1000)

# Quarantine rows with essential missing
essential_missing = df[df[['age','bmi','HbA1c_level','blood_glucose_level','diabetes']].isnull().any(axis=1)]
if not essential_missing.empty:
    essential_missing.to_csv(os.path.join(QUARANTINE,"essential_missing.csv"), index=False)
    df = df.drop(essential_missing.index)

# Impute remaining numeric missing with median
for col in ['age','bmi','HbA1c_level','blood_glucose_level']:
    df[col] = df[col].fillna(df[col].median())

# Encoding categorical
df['gender'] = df['gender'].str.lower().map({'male':1,'female':0}).fillna(0)
# smoking history -> group uncommon values as 'other'
df['smoking_history'] = df['smoking_history'].astype(str).str.lower()
smokemap = {'never':0, 'former':1, 'current':2, 'ever':2}
df['smoking_encoded'] = df['smoking_history'].map(smokemap).fillna(3)

# features and scaling
numeric_cols = ['age','bmi','HbA1c_level','blood_glucose_level']
scaler = StandardScaler()
df_scaled = df.copy()
df_scaled[numeric_cols] = scaler.fit_transform(df[numeric_cols])

# Save cleaned dataset
clean_path = os.path.join(OUT_DIR,"diabetes_clean.csv")
df.to_csv(clean_path, index=False)
df_scaled.to_csv(os.path.join(OUT_DIR,"diabetes_clean_scaled.csv"), index=False)

# Stratified split
train, test = train_test_split(df, test_size=0.2, stratify=df['diabetes'], random_state=42)
train.to_csv(os.path.join(OUT_DIR,"train.csv"), index=False)
test.to_csv(os.path.join(OUT_DIR,"test.csv"), index=False)

print("ETL complete. Outputs saved in", OUT_DIR)
