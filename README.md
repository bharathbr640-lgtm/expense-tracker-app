💰 Expense Tracker App (Data Science Project)
📌 Overview

This project is a data-driven Expense Tracker Dashboard built using Python and Streamlit.
It analyzes real-world credit card transaction data to understand spending behavior, trends, and financial insights.

🎯 Objective

To build an end-to-end data science project that:

Cleans raw financial transaction data
Categorizes expenses using MCC codes
Analyzes spending patterns
Visualizes insights through an interactive dashboard
🚀 Features
Data cleaning and preprocessing
MCC-based expense categorization
Category-wise spending analysis
Monthly trend analysis
Interactive dashboard (Streamlit)
KPI metrics:
Total Spending
Average Transaction
Total Transactions
Dynamic filtering by category
🛠️ Tech Stack
Python
Pandas
NumPy
Plotly
Streamlit
Matplotlib
📁 Project Structure
Expense-Tracker-App/
│
├── data/
│   └── expenses.csv (sample dataset)
│
├── images/
│   ├── expense_dashboard.png
│   ├── category_chart.png
│   ├── monthly_trend.png
│   └── pie_chart.png
│
├── outputs/
│
├── src/
│   ├── analysis.py
│   └── dashboard.py
│
├── bank_to_expense_cleaner.py
├── requirements.txt
└── README.md
📦 Dataset Information

This project uses a sample dataset (expenses.csv) for demonstration.

Due to GitHub file size limitations, large datasets are not included.

📁 Included:
data/expenses.csv → Sample dataset
📁 Not Included:
Raw transaction dataset
Large cleaned dataset
📸 Dashboard Screenshots
🏠 Full Dashboard

📊 Category-wise Spending

📈 Monthly Trend

🥧 Spending Distribution

⚙️ How to Run
pip install -r requirements.txt
python bank_to_expense_cleaner.py
streamlit run src/dashboard.py
📈 Insights
Identified top spending categories
Observed monthly spending trends
Built interactive dashboard for financial analysis
💡 Key Learnings
Data cleaning & preprocessing
Feature engineering using MCC codes
Data visualization
Dashboard development
🚀 Future Improvements
Budget alerts
ML-based prediction
Real-time tracking
Deployment
👨‍💻 Author

Bharath B R

⭐ Support

If you like this project, give it a ⭐ on GitHub!