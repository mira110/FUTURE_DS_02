"""
Script 1: Data Cleaning & Initial Exploration
Task 2 - Customer Retention & Churn Analysis
"""

import pandas as pd
import os

# Load the dataset
print("Loading data...")
df = pd.read_csv('data/telco_churn.csv')
print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# Clean the data
print("\nCleaning data...")

# Remove customerID (not needed)
df = df.drop('customerID', axis=1)

# Convert TotalCharges to numeric (fixes blank string errors)
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

# Drop rows with missing values (usually 11 rows)
df = df.dropna()

# Create a simple 0/1 column for Churn (0 = No, 1 = Yes)
df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)

# Save the cleaned data for future scripts
os.makedirs('/data', exist_ok=True)
df.to_csv('/data/telco_churn_cleaned.csv', index=False)
print("Cleaned data saved!")

# Print key metrics
print("\n" + "="*40)
print("KEY BASELINE METRICS")
print("="*40)
total = len(df)
churned = df['Churn_Numeric'].sum()
print(f"Total Customers: {total}")
print(f"Churned Customers: {churned} ({(churned/total)*100:.1f}%)")
print(f"Retained Customers: {total - churned} ({((total-churned)/total)*100:.1f}%)")
print(f"Average Tenure: {df['tenure'].mean():.1f} months")