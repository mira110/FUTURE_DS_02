"""
Script 2: Churn Rate Analysis
"""
import pandas as pd
import matplotlib.pyplot as plt
import os

# --- MAGIC FIX FOR VS CODE FOLDER PATHS ---
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'telco_churn.csv')
CHART_DIR = os.path.join(BASE_DIR, 'output', 'charts')
os.makedirs(CHART_DIR, exist_ok=True)

# 1. Load Raw Data
print("Loading data...")
df = pd.read_csv(DATA_PATH)

# 2. Clean Data (Doing it here to be safe)
df = df.drop('customerID', axis=1)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df = df.dropna()
df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)
print("Data cleaned successfully!")

# ---------------------------------------------------------
# CHART 1: Churn by Contract Type
# ---------------------------------------------------------
print("Creating Chart 1...")
contract_churn = df.groupby('Contract')['Churn_Numeric'].mean() * 100

plt.figure(figsize=(8, 5))
colors = ['#e74c3c', '#f39c12', '#2ecc71']
plt.bar(contract_churn.index, contract_churn.values, color=colors)

for i, v in enumerate(contract_churn.values):
    plt.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=12)

plt.title('Churn Rate by Contract Type', fontsize=16, fontweight='bold')
plt.xlabel('Contract Type', fontsize=12)
plt.ylabel('Churn Rate (%)', fontsize=12)
plt.ylim(0, 55)

plt.savefig(os.path.join(CHART_DIR, '01_churn_by_contract.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 01_churn_by_contract.png")

# ---------------------------------------------------------
# CHART 2: Churn by Payment Method
# ---------------------------------------------------------
print("Creating Chart 2...")
payment_churn = df.groupby('PaymentMethod')['Churn_Numeric'].mean() * 100

plt.figure(figsize=(10, 5))
colors = ['#e74c3c', '#f39c12', '#3498db', '#2ecc71']
plt.bar(payment_churn.index, payment_churn.values, color=colors)

for i, v in enumerate(payment_churn.values):
    plt.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=11)

plt.title('Churn Rate by Payment Method', fontsize=16, fontweight='bold')
plt.xlabel('Payment Method', fontsize=12)
plt.ylabel('Churn Rate (%)', fontsize=12)
plt.xticks(rotation=15, ha='right')
plt.ylim(0, 55)

plt.savefig(os.path.join(CHART_DIR, '02_churn_by_payment.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 02_churn_by_payment.png")

# ---------------------------------------------------------
# CHART 3: Churn by Tenure Group
# ---------------------------------------------------------
print("Creating Chart 3...")
def tenure_group(months):
    if months <= 6: return '0-6 months'
    elif months <= 12: return '7-12 months'
    elif months <= 24: return '13-24 months'
    elif months <= 48: return '25-48 months'
    else: return '49+ months'

df['Tenure_Group'] = df['tenure'].apply(tenure_group)
tenure_order = ['0-6 months', '7-12 months', '13-24 months', '25-48 months', '49+ months']
df['Tenure_Group'] = pd.Categorical(df['Tenure_Group'], categories=tenure_order, ordered=True)

tenure_churn = df.groupby('Tenure_Group')['Churn_Numeric'].mean() * 100

plt.figure(figsize=(10, 5))
colors = ['#c0392b', '#e74c3c', '#f39c12', '#2ecc71', '#27ae60']
plt.bar(tenure_churn.index, tenure_churn.values, color=colors)

for i, v in enumerate(tenure_churn.values):
    plt.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=12)

plt.title('Churn Rate by Customer Tenure', fontsize=16, fontweight='bold')
plt.xlabel('How Long They Have Been a Customer', fontsize=12)
plt.ylabel('Churn Rate (%)', fontsize=12)
plt.ylim(0, 65)

plt.savefig(os.path.join(CHART_DIR, '03_churn_by_tenure.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: 03_churn_by_tenure.png")

print("\n" + "="*40)
print("ALL CHARTS CREATED SUCCESSFULLY!")
print("="*40)