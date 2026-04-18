# 💰 Expense Tracker App

## 📌 Project Overview

The Expense Tracker App is a data science project that analyzes financial transaction data to understand spending behavior, identify patterns, and generate actionable insights.

This project simulates a real-world financial analytics system used by fintech companies, banks, and personal finance platforms.

## 🎯 Objective

To analyze transaction data and:

- Track user spending patterns 📊
- Categorize expenses automatically 🧾
- Identify high spending areas 🚨
- Analyze monthly trends 📈
- Support better financial decision-making 💡

## 🏭 Industry Relevance

Expense tracking and financial analytics are widely used in:

- Personal finance management
- Banking systems 🏦
- FinTech applications 💳
- Budget planning
- Business expense monitoring

Companies like:

- Google Pay
- PhonePe
- Paytm
- CRED
- Mint

use similar data-driven systems.

## 🛠️ Tech Stack

- Python 🐍
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit

## 📂 Project Structure

```text
Expense-Tracker-App/
│
├── data/
│   └── expenses.csv
│
├── images/
│   ├── dashboard.png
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
```

## 🔄 Workflow

1. Data Cleaning (Raw transactions → structured format)
2. Expense Categorization (using MCC / logic mapping)
3. Data Aggregation (category & monthly level)
4. Trend Analysis
5. Visualization (charts & dashboard)
6. Insight Generation

## 📊 Key Features

- Category-wise expense analysis
- Monthly spending trends
- Interactive dashboard (Streamlit)
- KPI metrics (Total, Average, Transactions)
- Dynamic filtering by category
- Clean modular pipeline

## 📈 Sample Output

The dashboard includes:

- Total spending 💰
- Average transaction value 📊
- Category-wise spending chart
- Monthly trend visualization 📈
- Spending distribution (pie chart)

![Dashboard Overview](images/dashboard.png)

## 🚀 How to Run

### 1. Clone Repository

```bash
git clone https://github.com/bharathbr640-lgtm/expense-tracker-app.git
cd expense-tracker-app
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Data Processing

```bash
python bank_to_expense_cleaner.py
```

### 5. Run Dashboard

```bash
streamlit run src/dashboard.py
```

## 📊 Output

Dashboard will open in browser:

```text
http://localhost:8501
```

## ⚠️ Limitations

- Uses sample dataset (not real-time data)
- No real-time transaction integration
- Category mapping may not be 100% accurate
- Large datasets are excluded due to GitHub size limits

## 🔮 Future Improvements

This project can be enhanced by:

### 📱 1. Mobile App Integration

- Build Android/iOS app for expense tracking

### 🤖 2. AI-Based Predictions

- Predict future expenses
- Budget recommendations

### 📊 3. Advanced Analytics

- Spending behavior clustering
- User segmentation

### 🌐 4. Real-Time Data Integration

- Connect to banking APIs
- Live expense tracking

### 🎯 5. Budget Alerts

- Notify overspending
- Monthly budget tracking

### 🌍 6. Deployment

- Deploy dashboard using Streamlit Cloud

## 📊 Visualizations

### Dashboard Overview

![Dashboard Overview](images/dashboard.png)

### Category-wise Spending

![Category-wise Spending](images/category_chart.png)

### Monthly Trend

![Monthly Trend](images/monthly_trend.png)

### Spending Distribution

![Spending Distribution](images/pie_chart.png)

## 🧠 Learning Outcomes

- Data cleaning & preprocessing
- Financial data analysis
- Feature engineering
- Data visualization
- Dashboard development
- Real-world problem solving

## 💼 Interview Explanation

> "This project analyzes financial transaction data to track spending behavior, categorize expenses, and generate insights using data analysis and an interactive dashboard."

## 👨‍💻 Author

Bharath B R

⭐ If you like this project, give it a star!
