import streamlit as st
import pandas as pd
import numpy as np

# Page Config
st.set_page_config(page_title="Banking Fraud Dashboard", page_icon="🏦", layout="wide")

st.title("🏦 Banking Transaction Fraud Detection System")
st.markdown("### Senior SQL Developer & Data Engineer Portfolio Project")

st.info("""
Welcome to the Fraud Detection Command Center. Use the sidebar to navigate through 
different analytics pages. The system connects to PostgreSQL to evaluate and monitor anomalies in real-time.
""")

# Mock Data Generation for fallback if DB is not connected
def get_dashboard_summary():
    # In production, this runs: SELECT COUNT(*) FROM fraud_alerts ...
    return {
        "Total Transactions Analyzed": "100,000",
        "Total Fraud Alerts": "5,000",
        "Critical High-Risk Alerts": "2,103",
        "Suspended Accounts": "142"
    }

metrics = get_dashboard_summary()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Transactions Analyzed", metrics["Total Transactions Analyzed"])
col2.metric("Total Fraud Alerts", metrics["Total Fraud Alerts"])
col3.metric("Critical Alerts", metrics["Critical High-Risk Alerts"], delta="+12% today", delta_color="inverse")
col4.metric("Suspended Accounts", metrics["Suspended Accounts"], delta="4", delta_color="inverse")

st.markdown("---")
st.subheader("System Architecture")
st.code("""
[Data Source: Python/Pandas] -> [Storage: PostgreSQL] -> [Logic: SQL Triggers/Procedures] -> [UI: Streamlit]
""", language="text")

st.write("Navigate to the **Pages** on the left to see SQL-driven analytics and investigation tools.")
