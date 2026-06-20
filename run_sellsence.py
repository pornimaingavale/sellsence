# run_sellsense.py

import pandas as pd

# Load cleaned data and predictions
df = pd.read_csv("../dataset/cleaned_black_friday.csv")
predictions = pd.read_csv("../dataset/predictions.csv")

# Merge predictions with original data if needed
df['Predicted_Sales'] = predictions['Predicted']

# Quick insights
print("=== Quick Insights ===")
print(f"Total records: {len(df)}")
print(f"Average predicted sales: {df['Predicted_Sales'].mean():.2f}")

# Top and low performing product categories
top_category = df.groupby('Product_Category_1')['Predicted_Sales'].sum().idxmax()
low_category = df.groupby('Product_Category_1')['Predicted_Sales'].sum().idxmin()
print(f"Top performing category: {top_category}")
print(f"Lowest performing category: {low_category}")

# Customer insights
top_age_group = df.groupby('Age')['Predicted_Sales'].sum().idxmax()
print(f"Most purchasing age group: {top_age_group}")
