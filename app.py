import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- PAGE CONFIG ---
st.set_page_config(page_title="Stock Forecast", layout="wide")
st.title("📈 Stock Forecast Dashboard")

# --- DATA LOADING ---
DATA_FILE = 'stock_data.xlsx'

def load_data():
    if os.path.exists(DATA_FILE):
        return pd.read_excel(DATA_FILE)
    return pd.DataFrame()

def save_data(new_df):
    if os.path.exists(DATA_FILE):
        old_df = pd.read_excel(DATA_FILE)
        # Combine old and new data
        combined = pd.concat([old_df, new_df], ignore_index=True)
        combined.to_excel(DATA_FILE, index=False)
    else:
        new_df.to_excel(DATA_FILE, index=False)

# --- SIDEBAR ---
st.sidebar.header("Upload New Data")
uploaded_file = st.sidebar.file_uploader("Upload Excel File", type=['xlsx'])

if uploaded_file:
    if st.sidebar.button("Update Graph"):
        new_data = pd.read_excel(uploaded_file)
        save_data(new_data)
        st.success("Updated! Refreshing...")
        st.rerun()

# --- MAIN GRAPH ---
df = load_data()
if not df.empty:
    # Ensure Date format
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date')
    
    # Selector
    if 'Ticker' in df.columns:
        ticker = st.selectbox("Select Stock", df['Ticker'].unique())
        plot_data = df[df['Ticker'] == ticker]
    else:
        plot_data = df

    # Graph
    fig = px.line(plot_data, x='Date', y='Forecast_Value', markers=True, title="Forecast Trend")
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Waiting for data... Please upload an Excel file.")
