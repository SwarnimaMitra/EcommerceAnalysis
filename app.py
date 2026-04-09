
import streamlit as st
import matplotlib.pyplot as plt

# ── Import everything from analysis.py ──
from analysis import *

from analysis import *

st.title("🛒 E-Commerce Dashboard")
st.header('Section Name')          # Section header

# Recreate any fig we need
fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(monthly['month_str'], monthly['payment_value'], color='#4ECDC4', marker='o')
ax.set_title('Monthly Revenue Trend')
plt.xticks(rotation=45)
plt.tight_layout()

st.pyplot(fig)

st.columns(3)                      # Split into columns


import streamlit as st

st.title("🛒 E-Commerce Dashboard")

st.header("📈 Monthly Revenue Trend")
st.image('outputs/chart1_monthly_revenue.png')

st.header("📊 Revenue by Product Category")
st.image('outputs/chart2_category_revenue.png')

st.header("💳 Payment Method Distribution")
st.image('outputs/chart3_payment_methods.png')

st.header("🗺️ Top 10 States by Revenue")
st.image('outputs/chart4_state_revenue.png')

st.header("📦 Order Status Distribution")
st.image('outputs/chart5_order_status.png')

st.header("📉 Month-over-Month Growth %")
st.image('outputs/chart6_mom_growth.png')