import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# 1. Load Cleaned Data
# ---------------------------
df = pd.read_csv("data/cleaned_expenses.csv")

print("Dataset Preview:")
print(df.head())

# ---------------------------
# 2. Convert Date
# ---------------------------
df['Date'] = pd.to_datetime(df['Date'])

# Create Month column
df['Month'] = df['Date'].dt.to_period('M')

# ---------------------------
# 3. Total Spending
# ---------------------------
total_spending = df['Amount'].sum()
print("\nTotal Spending:", total_spending)

# ---------------------------
# 4. Category-wise Spending
# ---------------------------
category_spending = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)

print("\nCategory-wise Spending:")
print(category_spending)

# ---------------------------
# 5. Monthly Spending Trend
# ---------------------------
monthly_spending = df.groupby('Month')['Amount'].sum()

# ---------------------------
# 6. Visualization
# ---------------------------

# Bar Chart
plt.figure(figsize=(8,5))
category_spending.plot(kind='bar', color='skyblue')
plt.title("Category-wise Spending")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/category_spending.png")
plt.close()

# Pie Chart
plt.figure(figsize=(6,6))
category_spending.plot(kind='pie', autopct='%1.1f%%')
plt.title("Spending Distribution")
plt.ylabel("")
plt.savefig("outputs/pie_chart.png")
plt.close()

# Monthly Trend
plt.figure(figsize=(10,5))
monthly_spending.plot(marker='o')
plt.title("Monthly Spending Trend")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/monthly_trend.png")
plt.close()

# ---------------------------
# 7. Insights
# ---------------------------

top_category = category_spending.idxmax()
print("\nTop Spending Category:", top_category)

# Overspending check
if category_spending[top_category] > 0.4 * total_spending:
    print("⚠️ Warning: High spending on", top_category)

print("\nAnalysis Completed!")