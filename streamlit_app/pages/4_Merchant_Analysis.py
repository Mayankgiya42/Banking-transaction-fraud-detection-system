import streamlit as st
import pandas as pd
import numpy as np

st.title("🏪 Merchant Risk Analysis")

st.write("Identifying high-risk nodes in the merchant network using `vw_merchant_fraud_stats`.")

merchants = pd.DataFrame({
    'Merchant Name': ['Merchant_402', 'Merchant_11', 'Merchant_89', 'Merchant_700', 'Merchant_22'],
    'Category': ['ELECTRONICS', 'TRAVEL', 'GAMING', 'RETAIL', 'TRAVEL'],
    'Total Txns': [1500, 1200, 800, 5000, 300],
    'Fraud Alerts': [120, 85, 60, 40, 35],
    'Risk Score': [92, 88, 75, 40, 85]
})

st.bar_chart(merchants.set_index('Merchant Name')['Risk Score'])
st.dataframe(merchants, use_container_width=True)
