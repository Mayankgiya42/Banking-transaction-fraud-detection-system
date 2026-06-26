import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(project_root)

from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar, render_kpi_card, get_mock_timeseries

st.set_page_config(page_title="Fraud Intelligence Center", page_icon="🏦", layout="wide", initial_sidebar_state="expanded")
apply_enterprise_styling()
render_sidebar()

# Header
render_header("Executive Overview", "High-level metrics and system-wide fraud intelligence trends.")

# --- TOP KPIs ---
c1, c2, c3, c4 = st.columns(4)
with c1: render_kpi_card("Total Tx Analyzed", "1,240,512", "12.4%", "good_up", "🔄")
with c2: render_kpi_card("Active Fraud Alerts", "5,103", "4.2%", "bad_up", "🚨")
with c3: render_kpi_card("High-Risk Nodes", "2,103", "1.5%", "bad_up", "⚠️")
with c4: render_kpi_card("Value at Risk", "₹42.5M", "₹1.2M", "good_down", "💰")

st.markdown("<br>", unsafe_allow_html=True)

# --- CHARTS ROW 1 ---
df_trend = get_mock_timeseries()
col_chart1, col_chart2 = st.columns([2.5, 1])

with col_chart1:
    st.markdown("### 📈 30-Day Fraud Volume vs Total Transactions")
    fig1 = go.Figure()
    # Area chart for total transactions (Subtle)
    fig1.add_trace(go.Scatter(x=df_trend['Date'], y=df_trend['Transactions'], fill='tozeroy', mode='lines', name='Total Txns', line=dict(color='#334155', width=2), fillcolor='rgba(51, 65, 85, 0.2)'))
    # Line chart for Fraud Alerts (Highlighted)
    fig1.add_trace(go.Scatter(x=df_trend['Date'], y=df_trend['Fraud Alerts'], mode='lines+markers', name='Fraud Alerts', line=dict(color='#EF4444', width=3), marker=dict(size=6, color='#EF4444', line=dict(width=1, color='#1E293B'))))
    fig1.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0), hovermode='x unified', legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
    st.plotly_chart(fig1, use_container_width=True)

with col_chart2:
    st.markdown("### 🎯 Risk Distribution")
    risk_data = pd.DataFrame({'Category': ['Low', 'Medium', 'High', 'Critical'], 'Count': [85000, 10000, 3000, 2000]})
    fig2 = px.pie(risk_data, values='Count', names='Category', hole=0.75, color='Category', color_discrete_map={'Low': '#10B981', 'Medium': '#F59E0B', 'High': '#f97316', 'Critical': '#EF4444'})
    fig2.update_traces(textposition='inside', textinfo='percent', hoverinfo='label+percent+value')
    fig2.update_layout(template='plotly_dark', plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', margin=dict(l=0, r=0, t=20, b=0), showlegend=True, legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5))
    st.plotly_chart(fig2, use_container_width=True)

# --- SYSTEM ARCHITECTURE ---
st.markdown("---")
st.markdown("### ⚙️ Pipeline Architecture & Database Health")
st.code("""
[Raw Data Stream (Kafka/Faker)] ──▶ [PostgreSQL (Core OLTP Storage)] 
                                                │
[Streamlit Frontend (UI Layer)] ◀── [Analytics Layer (Pandas/Polars)] ◀── [SQL Triggers & Stored Procedures]
""", language="sql")