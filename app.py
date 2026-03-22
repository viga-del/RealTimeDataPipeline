import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px

st.set_page_config(page_title="Crypto Dashboard", layout="wide")

st.title("🚀 Real-Time Crypto Analytics (SQL Powered)")

# Connect to database
conn = sqlite3.connect("crypto.db")

try:
    # Load data from SQL
    query = "SELECT * FROM crypto_prices"
    df = pd.read_sql(query, conn)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    # Sidebar
    st.sidebar.header("Controls")
    coin = st.sidebar.selectbox("Select Coin", ["bitcoin", "ethereum"])
    n = st.sidebar.slider("Rows", 10, 200, 50)
    threshold = st.sidebar.number_input("Alert if price >", value=3000)

    df = df.tail(n)

    # Metrics
    latest = df[coin].iloc[-1]
    prev = df[coin].iloc[-2] if len(df) > 1 else latest

    st.metric(f"{coin.upper()} Price", round(latest, 2), round(latest - prev, 2))

    # Alert
    if latest > threshold:
        st.warning(f"🚨 {coin.upper()} crossed {threshold}!")

    # Plotly chart
    fig = px.line(df, x="timestamp", y=coin, title=f"{coin.upper()} Price Trend")
    st.plotly_chart(fig, use_container_width=True)

    # Moving average
    df["MA"] = df[coin].rolling(5).mean()

    fig2 = px.line(df, x="timestamp", y=[coin, "MA"], title="Moving Average")
    st.plotly_chart(fig2, use_container_width=True)

    # 🔥 SQL Query Insights
    st.subheader("📊 SQL Insights")

    avg_query = f"SELECT AVG({coin}) FROM crypto_prices"
    avg_price = pd.read_sql(avg_query, conn).iloc[0, 0]

    st.write(f"Average {coin.upper()} price: **{round(avg_price, 2)} USD**")

    max_query = f"SELECT MAX({coin}) FROM crypto_prices"
    max_price = pd.read_sql(max_query, conn).iloc[0, 0]

    st.write(f"Max {coin.upper()} price: **{round(max_price, 2)} USD**")

    # Data table
    st.subheader("Recent Data")
    st.dataframe(df)

except Exception as e:
    st.write("Waiting for data...")
    st.write(e)