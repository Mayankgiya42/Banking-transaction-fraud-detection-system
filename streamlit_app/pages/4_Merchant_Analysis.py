import streamlit as st
import plotly.express as px
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar, get_mock_merchants, render_kpi_card

st.set_page_config(page_title="Merchant Analysis", layout="wide")
apply_enterprise_styling()
render_sidebar()

render_header("🏪 Merchant Network Analysis", "Identifying high-risk processing nodes in the merchant ecosystem via vw_merchant_fraud_stats.")

merchants = get_mock_merchants()

c1, c2, c3 = st.columns(3)
with c1: render_kpi_card("Monitored Merchants", "1,042", "0.0%", "neutral", "🏢")
with c2: render_kpi_card("High Risk Merchants", str(len(merchants[merchants['Risk Score'] > 80])), "12%", "bad_up", "⚠️")
with c3: render_kpi_card("Top Fraud Category", merchants.groupby('Category')['Fraud Alerts'].sum().idxmax(), "-", "neutral", "🛒")

st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🫧 Transaction Volume vs. Fraud Frequency")
    fig_bubble = px.scatter(merchants, x='Total Txns', y='Fraud Alerts', size='Risk Score', color='Category',
                            hover_name='Merchant Name', size_max=35, template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_bubble.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0))
    st.plotly_chart(fig_bubble, use_container_width=True)

with col2:
    st.markdown("### 🏆 Top High-Risk Merchants")
    top_merchants = merchants.sort_values(by='Risk Score', ascending=False).head(10)
    st.dataframe(top_merchants[['Merchant Name', 'Category', 'Risk Score']].style.background_gradient(subset=['Risk Score'], cmap='Reds', vmin=50, vmax=100), use_container_width=True, hide_index=True)