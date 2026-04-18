# Program Name: Expense Tracker Dashboard (Final Version)

import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# ---------------------------
# Load Data
# ---------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/cleaned_expenses.csv")
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    return df

df = load_data()

# ---------------------------
# Title
# ---------------------------
st.markdown("<h1 style='text-align: center;'>💰 Expense Tracker Dashboard</h1>", unsafe_allow_html=True)
st.markdown("---")

# ---------------------------
# Sidebar Filters
# ---------------------------
st.sidebar.header("🔍 Filters")

categories = st.sidebar.multiselect(
    "Select Category",
    options=sorted(df['Category'].dropna().unique()),
    default=sorted(df['Category'].dropna().unique())
)

filtered_df = df[df['Category'].isin(categories)]

# ---------------------------
# Handle Empty Data
# ---------------------------
if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# ---------------------------
# KPIs (Top Cards)
# ---------------------------
col1, col2, col3 = st.columns(3)

total = filtered_df['Amount'].sum()
avg = filtered_df['Amount'].mean()
transactions = filtered_df.shape[0]

col1.metric("💵 Total Spending", f"${total:,.0f}")
col2.metric("📊 Avg Transaction", f"${avg:,.2f}")
col3.metric("🧾 Total Transactions", f"{transactions:,}")

st.markdown("---")

# ---------------------------
# Charts Section
# ---------------------------
col4, col5 = st.columns(2)

# Category-wise Spending
category_data = (
    filtered_df
    .groupby('Category')['Amount']
    .sum()
    .reset_index()
    .sort_values(by='Amount', ascending=False)
)

fig1 = px.bar(
    category_data,
    x='Category',
    y='Amount',
    color='Category',
    title="Category-wise Spending",
    color_discrete_sequence=px.colors.qualitative.Set2
)

col4.plotly_chart(fig1, use_container_width=True)

# Pie Chart
fig2 = px.pie(
    category_data,
    names='Category',
    values='Amount',
    title="Spending Distribution",
    color_discrete_sequence=px.colors.qualitative.Pastel
)

col5.plotly_chart(fig2, use_container_width=True)

# ---------------------------
# Monthly Trend
# ---------------------------
monthly_data = (
    filtered_df
    .groupby('Month')['Amount']
    .sum()
    .reset_index()
)

fig3 = px.line(
    monthly_data,
    x='Month',
    y='Amount',
    markers=True,
    title="Monthly Spending Trend",
    color_discrete_sequence=["#00CC96"]
)

st.plotly_chart(fig3, use_container_width=True)

# ---------------------------
# Top Insight
# ---------------------------
top_category = category_data.iloc[0]['Category']

st.success(f"💡 Top Spending Category: {top_category}")

# ---------------------------
# Data Table
# ---------------------------
st.markdown("### 📋 Recent Transactions")
st.dataframe(filtered_df.head(10), use_container_width=True)

# ---------------------------
# Footer
# ---------------------------
st.markdown("---")
st.caption("Built by Bharath B R | Data Science Expense Tracker Project")