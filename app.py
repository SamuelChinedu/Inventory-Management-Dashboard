import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Page config
st.set_page_config(
    page_title="Inventory Management Dashboard - Update-24 Tech",
    page_icon="📦",
    layout="wide"
)

# Dark modern branding CSS
st.markdown("""
    <style>
    .main { background-color: #0f172a; color: white; padding-bottom: 100px; }
    .stApp { background-color: #0f172a; }
    h1, h2, h3 { color: #00d4ff !important; }
    .stMetric {
        background: #1e293b;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        border-left: 5px solid #00d4ff;
        box-shadow: 0 4px 20px rgba(0, 212, 255, 0.15);
    }
    .stMetric label { color: #94a3b8; font-size: 0.95rem; }
    .stMetric .stMetric-value { color: white; font-size: 2.2rem; font-weight: bold; }
    .low-stock { background: #7f1d1d !important; border-left: 5px solid #ef4444; }
    .footer {
        position: fixed;
        left: 0; bottom: 0; width: 100%;
        background-color: #0f172a;
        color: #94a3b8;
        text-align: center;
        padding: 1rem;
        font-size: 0.9rem;
        border-top: 1px solid #334155;
        z-index: 100;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("📦 Inventory Management Dashboard")
st.markdown("**Real-time stock overview & alerts** — Powered by Update-24 Tech Services")

# Generate realistic mock inventory data (10 products)
np.random.seed(42)
products = [
    "Laptop Pro", "Wireless Mouse", "USB-C Charger", "HDMI Cable", "External SSD 1TB",
    "Mechanical Keyboard", "Monitor 27\"", "Smartphone Case", "Power Bank 20000mAh", "Headphones"
]
categories = ["Electronics", "Accessories", "Accessories", "Cables", "Storage", 
              "Accessories", "Peripherals", "Accessories", "Power", "Audio"]
stock = np.random.randint(5, 150, 10)
cost_price = np.random.uniform(10, 1200, 10).round(2)
selling_price = cost_price * np.random.uniform(1.3, 2.5, 10).round(2)

df = pd.DataFrame({
    "Product": products,
    "Category": categories,
    "Stock Level": stock,
    "Cost Price (₦)": cost_price,
    "Selling Price (₦)": selling_price,
    "Total Value (₦)": stock * cost_price
})

# KPI calculations
total_value = df["Total Value (₦)"].sum()
low_stock = len(df[df["Stock Level"] <= 20])
out_of_stock = len(df[df["Stock Level"] == 0])
avg_stock = df["Stock Level"].mean()

# KPI cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Stock Value", f"₦{total_value:,.0f}")
col2.metric("Low Stock Items", low_stock, delta_color="inverse")
col3.metric("Out of Stock", out_of_stock, delta_color="inverse")
col4.metric("Average Stock Level", f"{avg_stock:.1f}")

# Stock Level Bar Chart
st.markdown("### 📊 Current Stock Levels")
fig_bar = px.bar(
    df.sort_values("Stock Level", ascending=False),
    x="Product",
    y="Stock Level",
    color="Stock Level",
    color_continuous_scale="RdYlGn_r",
    title="Inventory Stock by Product"
)
fig_bar.update_layout(showlegend=False)
st.plotly_chart(fig_bar, use_container_width=True)

# Low Stock Alerts Table
st.markdown("### ⚠️ Low Stock Alerts")
low_stock_df = df[df["Stock Level"] <= 20][["Product", "Category", "Stock Level", "Total Value (₦)"]]
st.dataframe(low_stock_df.style.format({"Total Value (₦)": "₦{:,.0f}"}), use_container_width=True)

# Category Breakdown Pie
st.markdown("### Category Distribution")
fig_pie = px.pie(
    df,
    values="Total Value (₦)",
    names="Category",
    title="Inventory Value by Category",
    color_discrete_sequence=px.colors.qualitative.Set2
)
st.plotly_chart(fig_pie, use_container_width=True)

# Footer
st.markdown("""
    <div class="footer">
        Built by <strong>Update-24 Tech Services</strong> — Intelligent Digital Solutions | Web • Mobile • AI • Data
    </div>
""", unsafe_allow_html=True)