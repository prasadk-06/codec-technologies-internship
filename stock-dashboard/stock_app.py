import streamlit as st
import yfinance as yf
import plotly.graph_objs as go

st.title("📈 Real-Time Stock Dashboard")

stock_symbol = st.text_input("Enter Stock Symbol (e.g., TCS, RELIANCE, INFY)")

if stock_symbol:
    data = yf.download(stock_symbol + ".NS", period="1mo")

    if not data.empty:
        st.subheader(f"Stock Data for {stock_symbol.upper()}")

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=data.index, y=data["Close"], name="Close Price"))
        fig.update_layout(title="Stock Price Trend", xaxis_title="Date", yaxis_title="Price")

        st.plotly_chart(fig)

        st.write("Latest Price:", round(data["Close"].iloc[-1], 2))
    else:
        st.error("Invalid stock symbol or no data found.")