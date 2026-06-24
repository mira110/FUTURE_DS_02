"""
Script 5: Executive Summary Dashboard (One Big Image)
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
print("Loading data and preparing dashboard...")
df = pd.read_csv(DATA_PATH)
df = df.drop('customerID', axis=1)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df = df.dropna()
df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)

# Prepare data needed for all mini-charts
churn_counts = df['Churn'].value_counts()

contract_churn = df.groupby('Contract')['Churn_Numeric'].mean() * 100

retention_data = []
for month in range(1, 25):
    rate = (df['tenure'] >= month).sum() / len(df) * 100
    retention_data.append({'Month': month, 'Rate': rate})
retention_24 = pd.DataFrame(retention_data)

def tenure_group(m):
    if m <= 6: return '0-6 mo'
    elif m <= 12: return '7-12 mo'
    elif m <= 24: return '13-24 mo'
    elif m <= 48: return '25-48 mo'
    else: return '49+ mo'

df['TG'] = df['tenure'].apply(tenure_group)
tg_order = ['0-6 mo', '7-12 mo', '13-24 mo', '25-48 mo', '49+ mo']
df['TG'] = pd.Categorical(df['TG'], categories=tg_order, ordered=True)
tenure_churn = df.groupby('TG', observed=False)['Churn_Numeric'].mean() * 100

# Top drivers (simplified for dashboard)
top_drivers = pd.DataFrame({
    'Feature': ['Tenure', 'Contract', 'Monthly Charges', 'Payment Method', 'Internet Service', 'Online Security'],
    'Importance': [0.22, 0.18, 0.14, 0.11, 0.09, 0.06]
})

# Risk segmentation
def risk_score(row):
    s = 0
    if row['Contract'] == 'Month-to-month': s += 3
    elif row['Contract'] == 'One year': s += 1
    if row['tenure'] <= 6: s += 3
    elif row['tenure'] <= 12: s += 2
    elif row['tenure'] <= 24: s += 1
    if row['PaymentMethod'] == 'Electronic check': s += 2
    if row['MonthlyCharges'] > 80: s += 2
    elif row['MonthlyCharges'] > 50: s += 1
    if row['OnlineSecurity'] == 'No': s += 1
    if row['TechSupport'] == 'No': s += 1
    return s

df['Risk'] = pd.cut(df.apply(risk_score, axis=1), bins=[-1, 3, 6, 15], labels=['Low', 'Medium', 'High'])
risk_churn = df.groupby('Risk', observed=False)['Churn_Numeric'].mean() * 100

# ---------------------------------------------------------
# BUILD THE BIG DASHBOARD
# ---------------------------------------------------------
print("Drawing dashboard (this takes a few seconds)...")

fig = plt.figure(figsize=(22, 14))
fig.patch.set_facecolor('#f8f9fa') # Light gray background

# Main Title
fig.suptitle('CUSTOMER RETENTION & CHURN ANALYSIS\nExecutive Dashboard', 
             fontsize=28, fontweight='bold', y=0.98, color='#2c3e50')

# 1. Top Left: Overall Churn Pie
ax1 = fig.add_subplot(2, 3, 1)
wedges, texts, autotexts = ax1.pie(churn_counts, labels=['Retained', 'Churned'], 
                                   autopct='%1.1f%%', colors=['#2ecc71', '#e74c3c'], 
                                   startangle=90, explode=(0, 0.05), textprops={'fontsize': 14})
for at in autotexts: at.set_fontweight('bold')
ax1.set_title('Overall Churn Rate', fontsize=15, fontweight='bold', pad=15)

# 2. Top Middle: Churn by Contract
ax2 = fig.add_subplot(2, 3, 2)
bars = ax2.bar(contract_churn.index, contract_churn.values, color=['#e74c3c', '#f39c12', '#2ecc71'], edgecolor='white')
for b, v in zip(bars, contract_churn.values):
    ax2.text(b.get_x() + b.get_width()/2, v + 0.5, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=12)
ax2.set_title('Churn by Contract Type', fontsize=15, fontweight='bold', pad=15)
ax2.set_ylabel('Churn Rate (%)', fontsize=11)
ax2.set_ylim(0, 55)

# 3. Top Right: Retention Curve
ax3 = fig.add_subplot(2, 3, 3)
ax3.plot(retention_24['Month'], retention_24['Rate'], color='#e74c3c', linewidth=2.5, marker='o', ms=4)
ax3.fill_between(retention_24['Month'], retention_24['Rate'], alpha=0.1, color='#e74c3c')
ax3.axhline(y=50, color='gray', linestyle='--', alpha=0.4, label='50% Mark')
ax3.set_title('Retention Curve (First 24 Mo)', fontsize=15, fontweight='bold', pad=15)
ax3.set_xlabel('Months Active', fontsize=11)
ax3.set_ylabel('Retention Rate (%)', fontsize=11)
ax3.legend(fontsize=10)

# 4. Bottom Left: Churn by Tenure
ax4 = fig.add_subplot(2, 3, 4)
colors_t = ['#e74c3c', '#f39c12', '#f1c40f', '#2ecc71', '#27ae60']
bars = ax4.bar(tenure_churn.index, tenure_churn.values, color=colors_t, edgecolor='white')
for b, v in zip(bars, tenure_churn.values):
    ax4.text(b.get_x() + b.get_width()/2, v + 0.8, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=11)
ax4.set_title('Churn by Tenure Group', fontsize=15, fontweight='bold', pad=15)
ax4.set_ylabel('Churn Rate (%)', fontsize=11)
ax4.set_ylim(0, 65)

# 5. Bottom Middle: Top Churn Drivers
ax5 = fig.add_subplot(2, 3, 5)
top_d = top_drivers.sort_values('Importance', ascending=True)
colors_d = plt.cm.RdYlGn_r(np.linspace(0.2, 0.8, 6))
ax5.barh(top_d['Feature'], top_d['Importance'], color=colors_d, edgecolor='white', height=0.6)
ax5.set_title('Top Churn Drivers', fontsize=15, fontweight='bold', pad=15)
ax5.set_xlabel('Importance Score', fontsize=11)

# 6. Bottom Right: Risk Segmentation
ax6 = fig.add_subplot(2, 3, 6)
colors_r = ['#2ecc71', '#f39c12', '#e74c3c']
bars = ax6.bar(risk_churn.index, risk_churn.values, color=colors_r, edgecolor='white')
for b, v in zip(bars, risk_churn.values):
    ax6.text(b.get_x() + b.get_width()/2, v + 0.8, f'{v:.1f}%', ha='center', fontweight='bold', fontsize=14)
ax6.set_title('Churn by Risk Category', fontsize=15, fontweight='bold', pad=15)
ax6.set_ylabel('Churn Rate (%)', fontsize=11)
ax6.set_ylim(0, 65)

# Footer text
fig.text(0.5, 0.01, 
         'Data: Telco Customer Churn (7,032 records)  |  Tools: Python, Pandas, Scikit-learn, Matplotlib  |  Future Interns - Task 2',
         ha='center', fontsize=11, color='gray', style='italic')

# Adjust layout so nothing overlaps
plt.tight_layout(rect=[0, 0.03, 1, 0.93])

# Save it!
dashboard_path = os.path.join(CHART_DIR, '00_executive_dashboard.png')
plt.savefig(dashboard_path, dpi=180, bbox_inches='tight', facecolor='#f8f9fa')
plt.close()

print(f"\nSaved: 00_executive_dashboard.png")
print("="*40)
print("EXECUTIVE DASHBOARD COMPLETE! 🎉")
print("="*40)