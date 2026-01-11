import pandas as pd
import numpy as np
import os
from datetime import datetime

# 1. Define the Tickers supported by the app
tickers = [
    "ADANIPORTS", "ASIANPAINT", "AXISBANK", "BAJAJ-AUTO", "BAJAJFINSV", 
    "BAJFINANCE", "BHARTIARTL", "BPCL", "BRITANNIA", "CIPLA", "COALINDIA", 
    "DRREDDY", "EICHERMOT", "GAIL", "GRASIM", "HCLTECH", "HDFCBANK", 
    "HEROMOTOCO", "HINDALCO", "HINDUNILVR", "ICICIBANK", "INDUSINDBK", 
    "INFY", "IOC", "ITC", "JSWSTEEL", "KOTAKBANK", "LT", "MARUTI", 
    "NESTLEIND", "NTPC", "ONGC", "POWERGRID", "RELIANCE", "SBIN", 
    "SHREECEM", "SUNPHARMA", "TATAMOTORS", "TATASTEEL", "TCS", "TECHM", 
    "TITAN", "ULTRACEMCO", "UPL", "VEDL", "WIPRO", "ZEEL"
]

# 2. Define paths
paths = [
    "lstm_models/NIFTY50_cleaned.csv",
    "weighted_response/NIFTY50_cleaned.csv"
]

# Ensure folders exist
for path in paths:
    folder = os.path.dirname(path)
    if not os.path.exists(folder):
        os.makedirs(folder)

print(f"Generating Synthetic Data for {len(tickers)} companies...")

# 3. Generate Data
all_data = []
start_date = datetime(2014, 1, 1)
end_date = datetime(2025, 12, 30)
date_range = pd.date_range(start=start_date, end=end_date, freq='B')
n_days = len(date_range)

for ticker in tickers:
    # Randomized price path
    np.random.seed(42) # Seed fixed for consistency
    start_price = np.random.randint(500, 3000)
    returns = np.random.normal(loc=0.0005, scale=0.015, size=n_days)
    price_path = start_price * (1 + returns).cumprod()
    
    # Create DataFrame for this specific ticker
    df_ticker = pd.DataFrame({
        'Date': date_range,
        'Symbol': ticker,  # <--- THIS WAS MISSING
        'Series': 'EQ',
        'Prev Close': price_path,
        'Open': price_path,
        'High': price_path * 1.02,
        'Low': price_path * 0.98,
        'Last': price_path,
        'Close': price_path,
        'VWAP': price_path,
        'Volume': np.random.randint(10000, 500000, n_days),
        'Turnover': np.random.randint(1000000, 10000000, n_days),
        'Trades': np.random.randint(1000, 5000, n_days),
        'Deliverable Volume': np.random.randint(5000, 200000, n_days),
        '%Deliverble': np.random.uniform(0.3, 0.7, n_days)
    })
    
    all_data.append(df_ticker)

# 4. Combine and Save
print("Combining data...")
master_df = pd.concat(all_data)

for path in paths:
    master_df.to_csv(path, index=False)
    print(f"✅ Saved master dataset to: {path}")

print("Setup Complete! You can restart app.py now.")