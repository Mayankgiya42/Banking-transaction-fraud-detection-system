import streamlit as st
import pandas as pd
import numpy as np
import time
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar

st.set_page_config(page_title="Transaction Explorer", layout="wide")
apply_enterprise_styling()
render_sidebar()

render_header("🔍 Deep Transaction Explorer", "Direct query interface for the core ledger utilizing composite and partial B-Tree indexes.")

with st.expander("🛠️ Advanced Search Parameters", expanded=True):
    with st.form("search_form"):
        col1, col2, col3, col4 = st.columns(4)
        search_acc = col1.text_input("Account ID", placeholder="e.g. ACC-1234")
        search_merch = col2.text_input("Merchant ID", placeholder="e.g. M-889")
        min_amount = col3.number_input("Minimum Amount (₹)", value=0, step=1000)
        txn_type = col4.selectbox("Transaction Type", ["ALL", "DEBIT", "CREDIT", "TRANSFER"])
        
        search_btn = st.form_submit_button("Execute Database Query", type="primary")

if search_btn:
    with st.spinner("Executing indexed query..."):
        time.sleep(0.6) # Simulate execution time
        
        query_str = f"SELECT * FROM transactions WHERE amount >= {min_amount}"
        if search_acc: query_str += f" AND account_id = '{search_acc}'"
        if search_merch: query_str += f" AND merchant_id = '{search_merch}'"
        if txn_type != "ALL": query_str += f" AND type = '{txn_type}'"
        
        st.success(f"**Execution Plan Generated (12ms):** `{query_str}`")
        
        results = pd.DataFrame({
            'Txn ID': [f"TXN-{np.random.randint(100000, 999999)}" for _ in range(12)],
            'Timestamp': pd.date_range('2025-10-01', periods=12, freq='h'),
            'Account ID': [search_acc if search_acc else f"ACC-{np.random.randint(1000,9999)}" for _ in range(12)],
            'Merchant ID': [search_merch if search_merch else f"M-{np.random.randint(10,99)}" for _ in range(12)],
            'Type': [txn_type if txn_type != "ALL" else np.random.choice(['DEBIT', 'CREDIT']) for _ in range(12)],
            'Amount (₹)': np.random.uniform(max(500, min_amount), 150000, 12).round(2),
            'Status': np.random.choice(['COMPLETED', 'FAILED', 'PENDING'], 12, p=[0.8, 0.1, 0.1])
        })
        
        def highlight_status(val):
            color = '#10B981' if val == 'COMPLETED' else '#EF4444' if val == 'FAILED' else '#F59E0B'
            return f'color: {color}; font-weight: bold;'

        st.dataframe(results.style.map(highlight_status, subset=['Status']).format({'Amount (₹)': '₹{:,.2f}'}), use_container_width=True, hide_index=True)
        
        c1, c2, c3 = st.columns([1, 1, 4])
        c1.download_button("📥 Export CSV", data=results.to_csv(index=False).encode('utf-8'), file_name='query_results.csv', mime='text/csv', use_container_width=True)

st.markdown("<br><hr>", unsafe_allow_html=True)
st.markdown("""
**⚙️ DBA Optimization Note:**
Searches executed here bypass analytical tables and aggressively utilize the composite index created via:
`CREATE INDEX idx_txn_account_date ON transactions(account_id, transaction_date DESC);`
""")