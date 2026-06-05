import streamlit as st
import pandas as pd
import numpy as np

st.title("🚨 Fraud Alerts Overview")
st.write("Real-time stream of transactions flagged by SQL risk functions and triggers.")

# Fallback mock data
mock_data = pd.DataFrame({
    'Alert ID': range(1001, 1021),
    'Transaction ID': np.random.randint(50000, 99999, 20),
    'Account ID': np.random.randint(100, 999, 20),
    'Risk Score': np.random.randint(30, 100, 20),
    'Risk Category': np.random.choice(['MEDIUM', 'HIGH', 'CRITICAL'], 20),
    'Amount (₹)': np.random.uniform(5000, 500000, 20).round(2),
    'Status': ['NEW']*20
})

st.dataframe(mock_data.style.applymap(
    lambda val: 'background-color: #ffcccc' if val == 'CRITICAL' else '', 
    subset=['Risk Category']
), use_container_width=True)

st.button("Refresh SQL Query: SELECT * FROM vw_high_risk_transactions")
