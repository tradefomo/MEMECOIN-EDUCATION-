
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="MemeCoin Academy",
    page_icon="📈",
    layout="wide"
)

st.title("📈 MemeCoin Academy")
st.caption("Historical market analysis and education")

st.sidebar.header("Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Market Dashboard", "Chart Education", "Risk Education"]
)

if page == "Market Dashboard":
    st.header("Historical Market Dashboard")

    file = st.file_uploader(
        "Upload historical market data",
        type=["csv"]
    )

    if file is not None:
        try:
            data = pd.read_csv(file)
            data["date"] = pd.to_datetime(data["date"])
            data["price"] = pd.to_numeric(data["price"])
            data = data.sort_values("date")

            st.line_chart(data.set_index("date")["price"])
            st.dataframe(data)

        except Exception:
            st.error("Your CSV needs date and price columns.")

elif page == "Chart Education":
    st.header("Understanding Chart Patterns")

    st.subheader("Uptrend")
    st.write("A historical pattern of higher highs and higher lows.")
    st.line_chart([10, 13, 11, 16, 14, 19])

    st.subheader("Downtrend")
    st.write("A historical pattern of lower highs and lower lows.")
    st.line_chart([20, 16, 18, 12, 14, 8])

    st.subheader("Consolidation")
    st.write("Prices fluctuate within a relatively narrow range.")
    st.line_chart([10, 11, 10, 12, 11, 10])

    st.warning("Chart patterns cannot reliably predict future prices.")

elif page == "Risk Education":
    st.header("Meme Coin Risk Factors")

    st.warning("Extreme price volatility")
    st.warning("Pump-and-dump schemes")
    st.warning("Low liquidity")
    st.warning("Market manipulation")
    st.warning("Concentrated token ownership")

    st.info("Never share wallet passwords or recovery phrases.")
