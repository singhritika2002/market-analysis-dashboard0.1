import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

# --- PAGE SETUP ---
st.set_page_config(page_title="India Market Tracker", layout="wide")
st.title("📈 Real-Time India Market Analysis")
st.markdown("Build by [Your Name] | 2026 Project")

# --- SIDEBAR ---
st.sidebar.header("Settings")
# List of famous Indian stocks to choose from
symbol = st.sidebar.selectbox(
    "Select Company", 
    ("RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "TATAMOTORS.NS")
)

# --- FETCH DATA ---
@st.cache_data # This makes the app fast
def load_data(ticker):
    data = yf.Ticker(ticker)
    return data.history(period="1mo")

df = load_data(symbol)

# --- VISUALS ---
# Show the current price in a big box
current_price = df['Close'].iloc[-1]
price_change = current_price - df['Close'].iloc[-2]

col1, col2 = st.columns(2)
col1.metric("Current Price (INR)", f"₹{current_price:.2f}", f"{price_change:.2f}")

# Create the Chart
fig = go.Figure(data=[go.Scatter(x=df.index, y=df['Close'], line=dict(color='#00ff00'))])
fig.update_layout(title=f"{symbol} Trend (Last 30 Days)", template="plotly_dark")
st.plotly_chart(fig, use_container_width=True)

# Show the raw data table
if st.checkbox("Show Raw Data Table"):
    st.dataframe(df.tail(10))