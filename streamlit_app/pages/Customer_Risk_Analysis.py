import streamlit as st
import pandas as pd
import plotly.express as px
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar

st.set_page_config(page_title="Customer Risk Analysis", layout="wide")
apply_enterprise_styling()
render_sidebar()

render_header("🔒 Customer Risk Analysis", "Identify compromised accounts, review velocity limits, and analyze behavioral anomalies.")

accounts_data = pd.DataFrame({
    'Account ID': ["ACC-0204", "ACC-0519", "ACC-0882", "ACC-1024", "ACC-3051", "ACC-4012", "ACC-5590"],
    'Customer Name': ['Corp_A Ltd', 'John Doe', 'Tech Solutions', 'Jane Smith', 'Global Trade', 'Suspicious Entity', 'Retail Outlet'],
    'Total Alerts': [5, 4, 3, 3, 2, 8, 6],
    'Max Risk Score': [95, 88, 85, 82, 80, 99, 91],
    'Account Age (Days)': [120, 45, 300, 15, 600, 10, 30],
    'Status': ['SUSPENDED', 'SUSPENDED', 'ACTIVE', 'ACTIVE', 'ACTIVE', 'SUSPENDED', 'SUSPENDED']
})

col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🎯 Risk Score vs. Account Age (Velocity Mapping)")
    fig_scatter = px.scatter(
        accounts_data, x='Account Age (Days)', y='Max Risk Score', size='Total Alerts', color='Status', 
        color_discrete_map={'SUSPENDED': '#EF4444', 'ACTIVE': '#10B981'}, hover_name='Customer Name', size_max=25
    )
    fig_scatter.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig_scatter, use_container_width=True)

with col2:
    st.markdown("### 📋 Top Offenders Queue")
    st.dataframe(accounts_data, use_container_width=True, hide_index=True)

st.markdown("---")
st.markdown("### 💻 Detection Logic (Correlated Subquery)")
st.code("""
SELECT t.account_id, c.name, COUNT(f.id) as flag_count
FROM fraud_alerts f
JOIN transactions t ON f.transaction_id = t.id
JOIN accounts a ON t.account_id = a.id
JOIN customers c ON a.customer_id = c.id
WHERE f.risk_category = 'CRITICAL' AND f.created_at >= NOW() - INTERVAL '7 days'
GROUP BY t.account_id, c.name
HAVING COUNT(f.id) >= 2;
""", language="sql")