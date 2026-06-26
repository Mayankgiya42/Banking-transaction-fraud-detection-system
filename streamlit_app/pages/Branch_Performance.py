import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import sys, os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from utils.ui_helpers import apply_enterprise_styling, render_header, render_sidebar

st.set_page_config(page_title="Branch Performance", layout="wide")
apply_enterprise_styling()
render_sidebar()

render_header("🏢 Branch Risk Profiling", "Geographic clustering and branch-level anomaly detection maps.")

# Mock Branch Data
branches = pd.DataFrame({
    'Branch Name': [f"BR-{str(i).zfill(3)}" for i in range(1, 11)],
    'City': ['Mumbai', 'Delhi', 'Bangalore', 'Hyderabad', 'Chennai', 'Mumbai', 'Delhi', 'Pune', 'Kolkata', 'Bangalore'],
    'Total Volume (₹)': np.random.uniform(10_000_000, 50_000_000, 10),
    'Fraud Volume (₹)': np.random.uniform(500_000, 5_000_000, 10),
    'Fraud Incidents': np.random.randint(10, 150, 10)
})
branches['Fraud Rate (%)'] = (branches['Fraud Volume (₹)'] / branches['Total Volume (₹)']) * 100

# --- TOP SECTION: RISK QUADRANT & TABLE ---
c1, c2 = st.columns([1.5, 1])

with c1:
    st.markdown("### 🎯 Branch Risk Quadrant")
    
    # Scatter plot is highly professional for mapping risk vs volume
    fig_scatter = px.scatter(
        branches,
        x='Total Volume (₹)',
        y='Fraud Rate (%)',
        size='Fraud Incidents',
        color='City',
        hover_name='Branch Name',
        size_max=35,
        template='plotly_dark'
    )
    
    # Add dynamic quadrant lines for averages
    avg_vol = branches['Total Volume (₹)'].mean()
    avg_fraud = branches['Fraud Rate (%)'].mean()
    fig_scatter.add_vline(x=avg_vol, line_dash="dash", line_color="#64748B", opacity=0.5)
    fig_scatter.add_hline(y=avg_fraud, line_dash="dash", line_color="#64748B", opacity=0.5)
    
    fig_scatter.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=10, l=0, r=0, b=0),
        legend=dict(orientation="h", yanchor="bottom", y=1.05, xanchor="right", x=1)
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with c2:
    st.markdown("### 📊 Branch Financial Risk Matrix")
    
    # Sorted the dataframe so the highest risk branches appear at the top
    st.dataframe(
        branches[['Branch Name', 'City', 'Total Volume (₹)', 'Fraud Rate (%)']]
        .sort_values(by='Fraud Rate (%)', ascending=False)
        .style.format({'Total Volume (₹)': '₹{:,.2f}', 'Fraud Rate (%)': '{:.2f}%'})
        .background_gradient(subset=['Fraud Rate (%)'], cmap='OrRd', vmin=0, vmax=15),
        use_container_width=True, height=400, hide_index=True
    )

# --- BOTTOM SECTION: CITY RANKING ---
st.markdown("---")
st.markdown("### 🏙️ Total Fraud Volume by City")

# Aggregate data for the bar chart
city_data = branches.groupby('City')['Fraud Volume (₹)'].sum().reset_index().sort_values('Fraud Volume (₹)', ascending=True)

fig_bar = px.bar(
    city_data,
    x='Fraud Volume (₹)',
    y='City',
    orientation='h',
    template='plotly_dark',
    color='Fraud Volume (₹)',
    color_continuous_scale='Reds'
)

fig_bar.update_layout(
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)',
    margin=dict(t=10, l=0, r=0, b=0),
    coloraxis_showscale=False,
    height=300
)
st.plotly_chart(fig_bar, use_container_width=True)