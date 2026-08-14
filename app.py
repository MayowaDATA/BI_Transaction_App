import pandas as pd
import streamlit as st
import plotly.io as pio
pio.renderers.default = "browser"

import sys
import os
import time

sys.path.append(os.path.abspath("."))

#Browser tab configuration
st.set_page_config(
    page_title="Fintech Transaction Dashboard",
    page_icon="💳",
    layout="wide",
    initial_sidebar_state="expanded"
)

import datetime 

# Clean Executive Banner
col_title, col_status = st.columns([3, 1])

with col_title:
    st.title("💳 FinTech Transaction Analysis")
    st.caption("Real-time monitoring, transaction audits, and volume insights.")

with col_status:
    st.markdown(f"**Status:** 🟢 System Online")
    st.markdown(f"**Last Sync:** `{datetime.datetime.now().strftime('%d %b %Y | %H:%M')}`")

st.divider()  # Creates a subtle horizontal line separator

from Config.database import run_query
from Dashboard.Kpi_Calculation import calculate_kpis
from Dashboard.charts import transaction_status, transaction_type_distribution, daily_transaction_trend

st.set_page_config(page_title="Transaction Dashboard", layout="wide")
st.title("Fintech Transaction Analysis")

query = "SELECT * FROM clean_transaction_data"
df = run_query(query)

#sidebar for filters
st.sidebar.header("Dashboard Filters")

start_date = st.sidebar.date_input("Start Date", df["Date"].min())
end_date = st.sidebar.date_input("End Date", df["Date"].max())

transaction_types = st.sidebar.selectbox("Transaction Type", ["All"] + list(df["Transaction Type"].unique()))

df["Date"] = pd.to_datetime(df["Date"])

# Compare pure dates (.dt.date)
filtered_df = df[
    (df["Date"].dt.date >= start_date) & 
    (df["Date"].dt.date <= end_date)
]

if transaction_types != "All":
    filtered_df = filtered_df[filtered_df["Transaction Type"] == transaction_types]

#KPI Sessions
kpis = calculate_kpis(filtered_df)

col1, col2, col3= st.columns(3)
col1.metric("Total Transactions", kpis["Total Transactions"])
col2.metric("Total Amount", f"${kpis['Total Amount']:.2f}")
col3.metric("Successful Transactions", kpis['Successful Transactions'])

col4, col5, col6 = st.columns(3)
col4.metric("Failed Transactions", kpis['Failed Transactions'])
col5.metric("Failure Rate", f"{kpis['Failure Rate']:.2f}%")
col6.metric("Average Latency (ms)", f"{kpis['Average Latency']:.2f}")

#Charts
st.subheader("Transaction Status Distribution")
fig1 = transaction_status(filtered_df)
st.plotly_chart(fig1, use_container_width=True)

st.subheader("Transaction Type Distribution")
fig2 = transaction_type_distribution(filtered_df)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("Daily Transaction Trend")
fig3 = daily_transaction_trend(filtered_df)
st.plotly_chart(fig3, use_container_width=True) 


# Searchable table
st.subheader("Transaction Data Table")

# Search bar with a helpful placeholder
search_term = st.text_input(
    "🔍 Search by Transaction ID",
    placeholder="Type ID (e.g., TXN-1002)..."
)

# Filter logic
table_df = filtered_df.copy()
if search_term:
    table_df = table_df[table_df["Transaction ID"].astype(str).str.contains(search_term, case=False, na=False)]

# Check if results exist, then render styled dataframe
if table_df.empty:
    st.warning("⚠️ No transactions match your search.")
else:
    st.dataframe(
        table_df,
        use_container_width=True,  # Stretches table to fit the full width nicely
        hide_index=True            # Hides the 0, 1, 2 index numbers
    )

