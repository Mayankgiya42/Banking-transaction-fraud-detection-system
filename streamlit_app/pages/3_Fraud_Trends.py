import streamlit as st
import pandas as pd
import numpy as np

st.title("📈 Fraud Trends (Window Functions & Materialized Views)")

st.write("Visualizing moving averages and velocity tracking.")

dates = pd.date_range('2025-01-01', periods=30)
trends = pd.DataFrame({
    'Date': dates,
    'Daily Alerts': np.random.randint(50, 200, 30)
})
trends['7-Day Moving Avg'] = trends['Daily Alerts'].rolling(window=7).mean()

st.line_chart(trends.set_index('Date'))

st.markdown("""
**Underlying SQL Concept (Window Functions):**
```sql
SELECT transaction_date,
       COUNT(*) AS daily_alerts,
       AVG(COUNT(*)) OVER (ORDER BY transaction_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) as moving_avg
FROM fraud_alerts
GROUP BY transaction_date;
```
""")
