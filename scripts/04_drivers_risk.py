"""
Script 4: Churn Drivers (Feature Importance) & Customer Risk Scoring
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import os

# --- MAGIC FIX FOR VS CODE FOLDER PATHS ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'telco_churn.csv')
CHART_DIR = os.path.join(BASE_DIR, 'output', 'charts')
os.makedirs(CHART_DIR, exist_ok=True)

# 1. Load and Clean Data
print("Loading data...")
df = pd.read_csv(DATA_PATH)
df = df.drop('customerID', axis=1)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df = df.dropna()
df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)

# ---------------------------------------------------------
# CHART 6: What drives churn? (Feature Importance)
# ---------------------------------------------------------
print("Training AI model to find churn drivers...")

# AI models need numbers, not text. So we convert text columns to numbers.
cat_cols = df.select_dtypes(include='object').columns.tolist()
# Remove 'Churn' since we already have 'Churn_Numeric'
cat_cols = [c for c in cat_cols if c != 'Churn'] 

df_encoded = df.copy()
le = LabelEncoder()
for col in cat_cols:
    df_encoded[col] = le.fit_transform(df_encoded[col])

# Features (X) and Target (y)
X = df_encoded[cat_cols + ['MonthlyCharges', 'tenure', 'TotalCharges']]
y = df_encoded['Churn_Numeric']

# Train a Random Forest model (finds patterns automatically)
model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=6)
model.fit(X, y)

# Get the importance scores
importance_df = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

print("Top 5 Drivers:")
print(importance_df.head().to_string(index=False))

# Plot Top 8 Drivers
top8 = importance_df.head(8).sort_values('Importance', ascending=True)
plt.figure(figsize=(9, 6))
colors = plt.cm.Reds_r(np.linspace(0.3, 0.9, 8))
plt.barh(top8['Feature'], top8['Importance'], color=colors)
plt.title('Top 8 Factors Driving Customer Churn', fontsize=16, fontweight='bold')
plt.xlabel('How Important This Factor Is', fontsize=12)
plt.ylabel('')

plt.savefig(os.path.join(CHART_DIR, '06_churn_drivers.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 06_churn_drivers.png")


# ---------------------------------------------------------
# CHART 7: Customer Risk Segmentation
# ---------------------------------------------------------
print("Calculating customer risk scores...")

def risk_score(row):
    score = 0
    # Contract risk
    if row['Contract'] == 'Month-to-month': score += 3
    elif row['Contract'] == 'One year': score += 1
    # Tenure risk
    if row['tenure'] <= 6: score += 3
    elif row['tenure'] <= 12: score += 2
    elif row['tenure'] <= 24: score += 1
    # Payment risk
    if row['PaymentMethod'] == 'Electronic check': score += 2
    # High charges risk
    if row['MonthlyCharges'] > 80: score += 2
    elif row['MonthlyCharges'] > 50: score += 1
    # Missing add-ons risk
    if row['OnlineSecurity'] == 'No': score += 1
    if row['TechSupport'] == 'No': score += 1
    return score

df['Risk_Score'] = df.apply(risk_score, axis=1)
df['Risk_Category'] = pd.cut(df['Risk_Score'], bins=[-1, 3, 6, 15], 
                             labels=['Low Risk', 'Medium Risk', 'High Risk'])

# Calculate actual churn rate for each risk group
risk_churn = df.groupby('Risk_Category', observed=False)['Churn_Numeric'].mean() * 100

plt.figure(figsize=(8, 5))
colors = ['#2ecc71', '#f39c12', '#e74c3c']
bars = plt.bar(risk_churn.index, risk_churn.values, color=colors, edgecolor='white', linewidth=1.5)

for bar, val in zip(bars, risk_churn.values):
    plt.text(bar.get_x() + bar.get_width()/2, val + 1, f'{val:.1f}%', 
             ha='center', fontweight='bold', fontsize=14)

plt.title('Actual Churn Rate by Risk Category', fontsize=16, fontweight='bold')
plt.ylabel('Churn Rate (%)', fontsize=12)
plt.ylim(0, 70)

plt.savefig(os.path.join(CHART_DIR, '07_risk_segments.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 07_risk_segments.png")

print("\n" + "="*40)
print("DRIVERS & RISK ANALYSIS COMPLETE!")
print("="*40)