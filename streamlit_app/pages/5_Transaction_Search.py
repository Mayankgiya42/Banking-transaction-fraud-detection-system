import streamlit as st
import pandas as pd

st.title("🔍 Advanced Transaction Search")
st.write("Query the core database utilizing composite and partial indexes.")

search_query = st.text_input("Enter Account ID or Merchant ID to search:")
if st.button("Search"):
    st.success(f"Executing: `SELECT * FROM transactions WHERE account_id = '{search_query}'`")
    st.write("*(Simulated Result)*")
    st.dataframe(pd.DataFrame({
        'Transaction ID': [1001, 1002, 1003],
        'Amount': [5000, 120000, 450],
        'Type': ['DEBIT', 'DEBIT', 'CREDIT'],
        'Status': ['COMPLETED', 'FAILED', 'COMPLETED']
    }))

st.markdown("""
**Index Optimization Note:**
Searches here utilize the composite index created via:
`CREATE INDEX idx_txn_account_date ON transactions(account_id, transaction_date DESC);`
""")
