import streamlit as st
import pandas as pd
import numpy as np
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar

st.set_page_config(page_title="Fraud Monitoring", layout="wide")
apply_enterprise_styling()
render_sidebar()

render_header("🚨 Live Alert Stream", "Real-time stream of transactions flagged by SQL risk functions and active triggers.")

# Filters inside an enterprise-styled container
with st.container():
    st.markdown("#### 🎛️ Alert Triage Filters")
    fc1, fc2, fc3, fc4 = st.columns(4)
    risk_filter = fc1.selectbox("Risk Severity", ["All", "CRITICAL", "HIGH", "MEDIUM"])
    status_filter = fc2.selectbox("Alert Status", ["NEW", "INVESTIGATING", "ESCALATED", "RESOLVED"])
    start_date = fc3.date_input("Start Date", pd.to_datetime("today") - pd.Timedelta(days=7))
    end_date = fc4.date_input("End Date", pd.to_datetime("today"))

# Mock Data Generation
mock_alerts = pd.DataFrame({
    'Alert ID': [f"ALT-{i}" for i in range(1001, 1021)],
    'Timestamp': pd.date_range(start_date, periods=20, freq='h'),
    'Account ID': [f"ACC-{np.random.randint(1000, 9999)}" for _ in range(20)],
    'Risk Score': np.random.randint(40, 100, 20),
    'Severity': np.random.choice(['MEDIUM', 'HIGH', 'CRITICAL'], 20, p=[0.3, 0.5, 0.2]),
    'Amount (₹)': np.random.uniform(1000, 500000, 20).round(2),
    'Trigger Rule': np.random.choice(['Velocity Check', 'Geo-Anomaly', 'High Value Transfer', 'Known Bad IP'], 20)
})

if risk_filter != "All":
    mock_alerts = mock_alerts[mock_alerts['Severity'] == risk_filter]

c1, c2 = st.columns([3.5, 1])

with c1:
    def style_severity(val):
        colors = {'CRITICAL': '#EF4444', 'HIGH': '#F59E0B', 'MEDIUM': '#3B82F6'}
        bg_color = colors.get(val, '#1E293B')
        return f'background-color: {bg_color}; color: white; font-weight: 600; border-radius: 4px;'
    
    st.dataframe(
        mock_alerts.style.map(style_severity, subset=['Severity']).format({'Amount (₹)': '₹{:,.2f}'}),
        use_container_width=True, height=500
    )

with c2:
    st.markdown("### ⚡ Quick Actions")
    if st.button("🔄 Refresh Data Stream", use_container_width=True, type="primary"):
        st.rerun()
    st.download_button("📥 Export View (CSV)", data=mock_alerts.to_csv(index=False).encode('utf-8'), file_name='fraud_alerts.csv', mime='text/csv', use_container_width=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.info("ℹ️ **Active View:** `vw_high_risk_transactions`.\n\nData refreshed every 60 seconds via pg_notify.")