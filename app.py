import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="Crypto Dashboard", layout="wide")

st.title("🚀 Real-Time Crypto Analytics Dashboard")

try:
    # Load data
    df = pd.read_csv("crypto.csv", names=["bitcoin", "ethereum", "timestamp"])
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    
    st.sidebar.header("⚙️ Controls")

    coin = st.sidebar.selectbox("Select Coin", ["bitcoin", "ethereum"])
    n = st.sidebar.slider("Rows", 10, 200, 50)

    threshold = st.sidebar.number_input("🚨 Alert if price >", value=3000)

    # Filter data
    df = df.tail(n)

    
    latest = df[coin].iloc[-1]
    prev = df[coin].iloc[-2] if len(df) > 1 else latest

    st.metric(
        f"💰 {coin.upper()} Price (USD)",
        round(latest, 2),
        round(latest - prev, 2)
    )

    # 🚨 ALERT FEATURE
    if latest > threshold:
        st.warning(f"🚨 {coin.upper()} crossed {threshold}!")

    st.subheader(f"📈 {coin.upper()} Price Trend (Interactive)")

    fig = px.line(
        df,
        x="timestamp",
        y=coin,
        title=f"{coin.upper()} Price Trend",
        markers=True
    )

    st.plotly_chart(fig, use_container_width=True)

   
    df["MA"] = df[coin].rolling(5).mean()

    st.subheader("📊 Moving Average (Trend Analysis)")

    fig2 = px.line(
        df,
        x="timestamp",
        y=[coin, "MA"],
        title="Price vs Moving Average"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("🔥 Peak Price")
    max_price = df[coin].max()
    st.write(f"Highest {coin.upper()} price in selected range: **{round(max_price, 2)} USD**")

    
    st.subheader("📋 Recent Data")
    st.dataframe(df)

except Exception as e:
    st.write("⏳ Waiting for data...")
    st.write(e)