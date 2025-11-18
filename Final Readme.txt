1️⃣ Validate Schema

Check columns exist:

gender, age, hypertension, ...


Invalid rows → stored in quarantine.

2️⃣ Clean Data

Handle missing values

Fix wrong types

Remove impossible values

3️⃣ Encode columns

gender → 0/1

smoking_history → one-hot

Scale numerics using z-score

4️⃣ Stratified split

Keeps diabetes=1 and diabetes=0 balanced.

5️⃣ Summary statistics

Mean

Std

Min, Median, Max

Missing %

6️⃣ Correlation Analysis

Pearson correlation

Stored in correlation.json

7️⃣ Risk Groups

Compute diabetes % for:

Elderly

Obese

Hypertension

Heart disease

High glucose

Smokers

Saved in risk_groups.csv

8️⃣ Plots (saved to /out/plots/)

Histograms

Boxplots

Smoking vs diabetes bar chart

9️⃣ Multicollinearity

If two features correlate too much (>0.8)
→ Warning saved in multicollinearity.txt

               ┌────────────────────┐
               │   Load Dataset      │
               └─────────┬──────────┘
                         │
                         ▼
            ┌────────────────────────────┐
            │ Validate Schema + Datatypes │
            └─────────┬──────────────────┘
                      │
                      ▼
        ┌─────────────────────────────────┐
        │ Clean Data + Quarantine Bad Rows │
        └─────────┬────────────────────────┘
                  │
                  ▼
     ┌────────────────────────────┐
     │ Encode + Z-Score Normalize │
     └─────────┬──────────────────┘
               │
               ▼
     ┌───────────────────────┐
     │ Stratified Train/Test │
     └───────┬───────────────┘
             │
             ▼
   ┌──────────────────────────────┐
   │ Summary Stats + Correlation  │
   └──────────┬───────────────────┘
              │
              ▼
     ┌──────────────────────────┐
     │ Risk Groups Calculation  │
     └──────────┬───────────────┘
                │
                ▼
   ┌────────────────────────────────┐
   │ Generate Plots + Save Outputs │
   └────────────────────────────────┘
