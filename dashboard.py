import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

st.title("📈 Financial Data Dashboard")

# -------------------------
# Load Data
# -------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Stock_Market_Dataset.csv")
    
    # Clean column names
    df.columns = df.columns.str.strip()
    
    # Parse dates
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)
    df.sort_values('Date', inplace=True)
    
    # Remove commas in numeric columns and convert to float
    for col in df.columns[1:]:  # skip Date column
        df[col] = df[col].astype(str).str.replace(',', '').astype(float)
    
    # Compute daily returns for all numeric columns
    for col in df.columns[1:]:
        df[f"{col}_Daily_Return"] = df[col].pct_change()
    
    return df

df = load_data()

# -------------------------
# Dataset Overview
# -------------------------
st.header("Dataset Overview")
st.dataframe(df.head())
st.write(f"Total records: {len(df)}")

# -------------------------
# Multi-Asset Selection
# -------------------------
st.header("Select Asset(s) to Visualize")
assets = st.multiselect(
    "Choose one or more assets",
    options=df.columns[1:21],  # numeric columns only
    default=["Apple_Price"]     # default selection
)

if assets:
    # -------------------------
    # Asset Closing Price Over Time
    # -------------------------
    st.subheader("Asset Price Over Time")
    st.line_chart(df.set_index('Date')[assets])

    # -------------------------
    # Daily Returns Distribution
    # -------------------------
    st.subheader("Distribution of Daily Returns")
    fig, ax = plt.subplots(figsize=(10,5))
    for asset in assets:
        sns.kdeplot(df[f"{asset}_Daily_Return"].dropna(), label=asset, ax=ax)
    ax.set_xlabel("Daily Return")
    ax.set_ylabel("Density")
    ax.legend()
    st.pyplot(fig)

# -------------------------
# Correlation Matrix
# -------------------------
st.header("Correlation Matrix")
corr = df[[col for col in df.columns[1:21]]].corr()  # numeric columns
fig2, ax2 = plt.subplots(figsize=(12,8))
sns.heatmap(corr, annot=True, cmap='coolwarm', ax=ax2)
st.pyplot(fig2)

# -------------------------
# Interactive Date Filter
# -------------------------
st.header("Filter by Date")
start_date = st.date_input("Start Date", df['Date'].min())
end_date = st.date_input("End Date", df['Date'].max())

filtered_df = df[(df['Date'] >= pd.to_datetime(start_date)) & 
                 (df['Date'] <= pd.to_datetime(end_date))]

st.write(f"Displaying {len(filtered_df)} records from {start_date} to {end_date}")

if assets:
    st.line_chart(filtered_df.set_index('Date')[assets])
