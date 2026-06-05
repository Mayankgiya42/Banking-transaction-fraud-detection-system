import streamlit as st
import pandas as pd
import numpy as np

st.title("🔒 Suspicious & Suspended Accounts")
st.write("Accounts restricted by `sp_suspend_high_risk_accounts()`.")

# Fallback mock data
accounts_data = pd.DataFrame({
    'Account ID': [204, 519, 882, 1024, 3051],
    'Customer Name': ['Customer_102', 'Customer_54', 'Customer_88', 'Customer_991', 'Customer_20'],
    'Total Alerts': [5, 4, 3, 3, 2],
    'Max Risk Score': [95, 88, 85, 82, 80],
    'Status': ['SUSPENDED']*5
})

st.table(accounts_data)

st.markdown("""
**Underlying SQL Concept (Correlated Subquery & Having):**
```sql
SELECT t.account_id, c.name, COUNT(f.id)
FROM fraud_alerts f
JOIN transactions t ON f.transaction_id = t.id
JOIN accounts a ON t.account_id = a.id
JOIN customers c ON a.customer_id = c.id
WHERE f.risk_category = 'CRITICAL'
GROUP BY t.account_id, c.name
HAVING COUNT(f.id) >= 2;
```
""")
