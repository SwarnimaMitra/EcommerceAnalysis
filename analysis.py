import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Kumari@123',  # your mysql password
    database='ecommerce_db'
)
# Test: load orders table
df = pd.read_sql('SELECT * FROM olist_orders_dataset LIMIT 5', conn)
print(df)

import matplotlib.pyplot as plt

import os
os.makedirs('outputs', exist_ok=True)
# Load and merge data
orders = pd.read_csv('data/olist_orders_dataset.csv', parse_dates=['order_purchase_timestamp'])
payments = pd.read_csv('data/olist_order_payments_dataset.csv')
df = orders.merge(payments, on='order_id')
products = pd.read_csv('data/olist_products_dataset.csv')
order_items = pd.read_csv('data/olist_order_items_dataset.csv')
customers = pd.read_csv('data/olist_customers_dataset.csv')

# Fix datetime
orders['order_purchase_timestamp'] = pd.to_datetime(orders['order_purchase_timestamp'], errors='coerce')

# Main merged df
df = orders.merge(payments, on='order_id')
delivered = df[df['order_status'] == 'delivered'].copy()
delivered['order_purchase_timestamp'] = pd.to_datetime(delivered['order_purchase_timestamp'], errors='coerce')
delivered['month'] = delivered['order_purchase_timestamp'].dt.to_period('M')

# ── Chart 1 — Monthly Revenue Trend ───────────────────────
monthly = delivered.groupby('month')['payment_value'].sum().reset_index()
monthly['month_str'] = monthly['month'].astype(str)

fig, ax = plt.subplots(figsize=(12, 5))
ax.fill_between(monthly['month_str'], monthly['payment_value'], alpha=0.3, color='#4ECDC4')
ax.plot(monthly['month_str'], monthly['payment_value'], color='#4ECDC4', linewidth=2.5, marker='o')
ax.set_title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
ax.set_xlabel('Month')
ax.set_ylabel('Revenue (BRL)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/chart1_monthly_revenue.png')
plt.close()
print("✅ Chart 1 saved")

# ── Chart 2 — Revenue by Product Category ─────────────────
df2 = order_items.merge(payments, on='order_id').merge(products, on='product_id')
category_revenue = df2.groupby('product_category_name')['payment_value'].sum().sort_values(ascending=True).tail(10)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(category_revenue.index, category_revenue.values, color='#FF6B6B')
ax.set_title('Top 10 Product Categories by Revenue', fontsize=14, fontweight='bold')
ax.set_xlabel('Revenue (BRL)')
plt.tight_layout()
plt.savefig('outputs/chart2_category_revenue.png')
plt.close()
print("✅ Chart 2 saved")

# ── Chart 3 — Payment Method Distribution ─────────────────
payment_counts = payments['payment_type'].value_counts()

fig, ax = plt.subplots(figsize=(7, 7))
colors = ['#4ECDC4', '#FF6B6B', '#FFE66D', '#A8E6CF']
ax.pie(payment_counts.values, labels=payment_counts.index, autopct='%1.1f%%',
       colors=colors, startangle=140)
ax.set_title('Payment Method Distribution', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/chart3_payment_methods.png')
plt.close()
print("✅ Chart 3 saved")

# ── Chart 4 — Top 10 States by Revenue ────────────────────
df4 = df.merge(customers, on='customer_id')
state_revenue = df4.groupby('customer_state')['payment_value'].sum().sort_values(ascending=False).head(10)

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(state_revenue.index, state_revenue.values, color='#6C63FF')
ax.set_title('Top 10 States by Revenue', fontsize=14, fontweight='bold')
ax.set_xlabel('State')
ax.set_ylabel('Revenue (BRL)')
plt.tight_layout()
plt.savefig('outputs/chart4_state_revenue.png')
plt.close()
print("✅ Chart 4 saved")

# ── Chart 5 — Order Status Distribution ───────────────────
status_counts = orders['order_status'].value_counts()

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(status_counts.index, status_counts.values, color='#FFA07A')
ax.set_title('Order Status Distribution', fontsize=14, fontweight='bold')
ax.set_xlabel('Status')
ax.set_ylabel('Count')
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig('outputs/chart5_order_status.png')
plt.close()
print("✅ Chart 5 saved")

# ── Chart 6 — Month-over-Month Growth % ───────────────────
monthly['growth'] = monthly['payment_value'].pct_change() * 100
monthly_clean = monthly.dropna(subset=['growth'])

colors = ['#2ECC71' if x >= 0 else '#E74C3C' for x in monthly_clean['growth']]

fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(monthly_clean['month_str'], monthly_clean['growth'], color=colors)
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title('Month-over-Month Revenue Growth %', fontsize=14, fontweight='bold')
ax.set_xlabel('Month')
ax.set_ylabel('Growth %')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('outputs/chart6_mom_growth.png')
plt.close()
print("✅ Chart 6 saved")

print("\n🎉 All 6 charts saved in outputs/ folder!")
