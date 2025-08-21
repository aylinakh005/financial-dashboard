FINANCIAL DATA DASHBOARD
An interactive Streamlit dashboard to visualize, analyze, and compare historical financial data, including stocks, commodities, and cryptocurrencies. Users can explore price trends, daily returns, and correlations across multiple assets with dynamic filtering and multi-asset comparisons.

Features:

1.Dynamic Asset Selection: Choose one or more assets to visualize from the dataset.
2.Interactive Time Filtering: Filter data by specific date ranges.
3.Price Visualization: Plot closing prices over time for selected assets.
4.Daily Returns Analysis: Visualize daily returns with distribution plots for selected assets.
5.Correlation Matrix: Explore relationships between assets using a heatmap.
6.Multi-Asset Comparison: Compare trends of multiple assets on the same chart.
7.Automated Data Cleaning: Handles messy CSV data, including commas in numbers and date parsing.

DATASET:
The dashboard uses a CSV file Stock_Market_Dataset.csv with the following columns:
Date, Natural_Gas_Price, Crude_oil_Price, Copper_Price, Bitcoin_Price, Platinum_Price, Ethereum_Price, S&P_500_Price, Nasdaq_100_Price, Apple_Price, Tesla_Price, Microsoft_Price, Silver_Price, Google_Price, Nvidia_Price, Berkshire_Price, Netflix_Price, Amazon_Price, Meta_Price, Gold_Price

INSTALLATION:
Clone the repository:
 git clone https://github.com/aylinakh005/financial-dashboard.git
 cd financial-dashboard


Install dependencies:
 pip install -r requirements.txt


Run the Streamlit app:
 streamlit run app.py

USAGE:
 Upload or place the dataset (Stock_Market_Dataset.csv) in the project folder.
 Launch the Streamlit app with the command above.
 Use the asset selector to choose one or more financial assets.
 Filter the data using start and end dates.
 Explore price trends, daily returns, and correlation matrices interactively.

TECHNOLOGIES USED
 Python – Data processing and logic
 Pandas – Data cleaning and manipulation
 Matplotlib & Seaborn – Visualization
 Streamlit – Interactive web dashboard