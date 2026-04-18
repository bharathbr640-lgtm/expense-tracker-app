💰 Expense Tracker App (Data Science Project)
📌 Overview

This project is a data-driven Expense Tracker Dashboard built using Python and Streamlit.
It analyzes real-world credit card transaction data to help understand spending behavior, trends, and financial insights.

🎯 Objective

To build an end-to-end data science project that:

Cleans raw financial transaction data
Categorizes expenses using MCC codes
Analyzes spending patterns
Visualizes insights through an interactive dashboard
📊 Features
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
│ ├── cleaned_expenses.csv
│ └── credit_card_transactions-ibm_v2.csv
│
├── images/
│ ├── dashboard.png
│ ├── category_chart.png
│ ├── monthly_trend.png
│ └── pie_chart.png
│
├── outputs/
│
├── src/
│ ├── analysis.py
│ └── dashboard.py
│
├── bank_to_expense_cleaner.py
├── requirements.txt
├── README.md
└── venv/

📦 Dataset Information

This project uses a sample dataset (expenses.csv) for demonstration purposes.

Due to GitHub file size limitations, the full dataset is not included in this repository.

📁 Included:
data/expenses.csv → Sample dataset for testing and demonstration
📁 Not Included:
Large raw dataset (credit card transactions)
Full cleaned dataset
🔄 How Data Was Generated

The sample dataset was created from a larger transaction dataset by:

Cleaning raw transaction data
Mapping MCC codes to categories
Sampling a subset of data for reproducibility
⚠️ Note

This dataset represents aggregated transaction data, not an individual user's spending.


⚙️ How to Run the Project
1️⃣ Clone the Repository

git clone https://github.com/your-username/expense-tracker-app.git

cd expense-tracker-app

2️⃣ Create Virtual Environment (Optional)

Mac/Linux:
python3 -m venv venv
source venv/bin/activate

Windows:
python -m venv venv
venv\Scripts\activate

3️⃣ Install Dependencies

pip install -r requirements.txt

4️⃣ Run Data Cleaning Script

python bank_to_expense_cleaner.py

5️⃣ Run Dashboard

streamlit run src/dashboard.py

📸 Dashboard Screenshots

Full Dashboard


Category-wise Spending


Monthly Trend


Spending Distribution


📈 Results & Insights
Identified top spending categories
Observed monthly spending trends
Detected high concentration in certain expense categories
Built an interactive dashboard for real-time analysis
💡 Key Learnings
Real-world data cleaning
Feature engineering using MCC codes
Data visualization
Dashboard building with Streamlit
Business insights from data
🚀 Future Improvements
Budget alerts
Expense prediction using ML
User input tracking
Deploy online (Streamlit Cloud)
Mobile app integration
🧠 Interview Explanation

Problem:
Users lack visibility into their spending patterns.

Solution:
Built a system that processes transaction data, categorizes it, and provides insights via dashboard.

Impact:
Helps in better financial decision-making.

👨‍💻 Author

Bharath B R

⭐ Support

If you like this project, give it a ⭐ on GitHub!