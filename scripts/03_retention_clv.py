"""
Script 3: Retention Curve & Customer Lifetime Value (CLV)
"""
import pandas as pd
import matplotlib.pyplot as plt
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
# CHART 4: Customer Retention Curve
# ---------------------------------------------------------
print("Creating Retention Curve...")

retention_data = []
for month in range(1, 73): # Check up to 72 months (6 years)
    # How many customers stayed at least this long?
    survived = (df['tenure'] >= month).sum()
    retention_rate = (survived / len(df)) * 100
    retention_data.append({'Month': month, 'Retention_Rate': retention_rate})

retention_df = pd.DataFrame(retention_data)

plt.figure(figsize=(10, 5))
plt.plot(retention_df['Month'], retention_df['Retention_Rate'], 
         color='#2980b9', linewidth=2.5, marker='o', markersize=3)
plt.fill_between(retention_df['Month'], retention_df['Retention_Rate'], 
                 alpha=0.1, color='#2980b9')

# Add a line showing 50%
plt.axhline(y=50, color='red', linestyle='--', alpha=0.5, label='50% Retention Line')

plt.title('Customer Retention Curve', fontsize=16, fontweight='bold')
plt.xlabel('Months Active (Tenure)', fontsize=12)
plt.ylabel('% of Customers Still Active', fontsize=12)
plt.legend()
plt.xlim(0, 72)
plt.ylim(0, 105)

plt.savefig(os.path.join(CHART_DIR, '04_retention_curve.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 04_retention_curve.png")

# ---------------------------------------------------------
# CHART 5: Customer Lifetime Value (CLV)
# ---------------------------------------------------------
print("Calculating Customer Lifetime Value...")

# Simple CLV = Monthly Charges × Total Months they stayed
df['CLV'] = df['MonthlyCharges'] * df['tenure']

# Compare CLV of Retained vs Churned customers
clv_comparison = df.groupby('Churn')['CLV'].mean()

plt.figure(figsize=(8, 5))
colors = ['#2ecc71', '#e74c3c']
bars = plt.bar(clv_comparison.index, clv_comparison.values, color=colors, width=0.5)

# Add dollar labels on bars
for bar, val in zip(bars, clv_comparison.values):
    plt.text(bar.get_x() + bar.get_width()/2, val + 30, f'${val:,.0f}', 
             ha='center', fontweight='bold', fontsize=14)

plt.title('Average Customer Lifetime Value (CLV)', fontsize=16, fontweight='bold')
plt.xlabel('Customer Status', fontsize=12)
plt.ylabel('Average CLV ($)', fontsize=12)
plt.ylim(0, clv_comparison.max() * 1.2)

plt.savefig(os.path.join(CHART_DIR, '05_clv_comparison.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 05_clv_comparison.png")

# Print some lifetime stats
avg_life_churned = df[df['Churn'] == 'Yes']['tenure'].mean()
avg_life_retained = df[df['Churn'] == 'No']['tenure'].mean()

print("\n" + "="*40)
print("LIFETIME METRICS")
print("="*40)
print(f"Avg Lifetime (Churned customers):   {avg_life_churned:.1f} months")
print(f"Avg Lifetime (Retained customers):  {avg_life_retained:.1f} months")
print("ALL CHARTS CREATED SUCCESSFULLY!")
print("="*40)