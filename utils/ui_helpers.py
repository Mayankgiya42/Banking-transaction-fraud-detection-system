import streamlit as st
import pandas as pd
import numpy as np
import os
from datetime import datetime

def apply_enterprise_styling():
    """Injects custom CSS and defines Plotly theme settings."""
    css_path = os.path.join(os.path.dirname(__file__), "..", "styles", "style.css")
    try:
        with open(css_path, "r") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("style.css not found. Running with default Streamlit theme.")

def render_sidebar():
    """Renders the standard enterprise sidebar across all pages."""
    with st.sidebar:
        st.markdown("## 🏦 **TrustGuard Analytics**")
        st.markdown("---")
        
        # System Health Status
        st.markdown("### 🟢 System Status")
        st.markdown("""
        <div style='background: #1E293B; padding: 15px; border-radius: 8px; border: 1px solid #334155; margin-bottom: 20px;'>
            <div style='display: flex; justify-content: space-between; margin-bottom: 8px;'>
                <span style='color: #CBD5E1; font-size: 14px;'>Fraud Engine</span>
                <span style='color: #10B981; font-weight: bold; font-size: 14px;'>ONLINE</span>
            </div>
            <div style='display: flex; justify-content: space-between; margin-bottom: 8px;'>
                <span style='color: #CBD5E1; font-size: 14px;'>PostgreSQL DB</span>
                <span style='color: #10B981; font-weight: bold; font-size: 14px;'>ACTIVE 14ms</span>
            </div>
            <div style='display: flex; justify-content: space-between;'>
                <span style='color: #CBD5E1; font-size: 14px;'>ML Pipeline</span>
                <span style='color: #F59E0B; font-weight: bold; font-size: 14px;'>SYNCING</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.caption(f"👤 Current User: **Admin_Prod**")
        st.caption(f"🕒 Last Refresh: **{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}**")
        st.caption("🛡️ v3.0.0 Enterprise | Platform Sec")

def render_header(title, subtitle):
    """Renders a standardized page header."""
    st.markdown(f"""
    <div style="margin-bottom: 2rem;">
        <h1 style="margin-bottom: 0.2rem; font-size: 2.2rem; color: #F8FAFC;">{title}</h1>
        <p style="color: #94A3B8; font-size: 1.1rem; margin-top: 0;">{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)

def render_kpi_card(title, value, trend_value, trend_type="neutral", icon="📊"):
    """
    Renders a custom HTML KPI Card.
    trend_type: 'good_up', 'good_down', 'bad_up', 'bad_down', 'neutral'
    """
    trend_class_map = {
        'good_up': 'trend-up good',
        'good_down': 'trend-down good',
        'bad_up': 'trend-up bad',
        'bad_down': 'trend-down bad',
        'neutral': 'trend-neutral'
    }
    
    arrow = "↑" if "up" in trend_type else "↓" if "down" in trend_type else "−"
    trend_class = trend_class_map.get(trend_type, 'trend-neutral')
    
    html = f"""
    <div class="kpi-card">
        <div class="kpi-header">
            <span>{title}</span>
            <span style="font-size: 1.2rem;">{icon}</span>
        </div>
        <div class="kpi-value">{value}</div>
        <div class="kpi-trend {trend_class}">
            <span>{arrow} {trend_value}</span>
            <span style="color: #64748B; font-size: 0.75rem; margin-left: 4px;">vs last 24h</span>
        </div>
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --- MOCK DATA FUNCTIONS ---
@st.cache_data
def get_mock_timeseries():
    dates = pd.date_range(start="2025-09-01", periods=30, freq='D')
    return pd.DataFrame({
        'Date': dates,
        'Transactions': np.random.randint(80000, 120000, size=30),
        'Fraud Alerts': np.random.randint(100, 500, size=30)
    })

@st.cache_data
def get_mock_merchants():
    return pd.DataFrame({
        'Merchant Name': [f"Merchant_{i}" for i in range(1, 51)],
        'Category': np.random.choice(['Electronics', 'Travel', 'Retail', 'Digital Goods', 'Crypto'], 50),
        'Total Txns': np.random.randint(1000, 50000, 50),
        'Fraud Alerts': np.random.randint(5, 500, 50),
        'Risk Score': np.random.randint(10, 99, 50)
    })