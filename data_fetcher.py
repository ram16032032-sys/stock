
"""data_fetcher.py

Try to download data using yfinance. If not available or offline, fall back to data/sample_stock.csv.
"""
import os
import pandas as pd

def fetch(symbol='AAPL', period='3y', filename=None):
    try:
        import yfinance as yf
        df = yf.download(symbol, period=period)
        if df.empty:
            raise RuntimeError("yfinance returned empty dataframe")
        df = df.reset_index()[['Date','Close']]
    except Exception as e:
        print('yfinance fetch failed or unavailable; falling back to sample CSV. Error:', e)
        path = os.path.join(os.path.dirname(__file__), 'data', 'sample_stock.csv')
        if filename:
            path = filename
        df = pd.read_csv(path, parse_dates=['Date'])
    return df

if __name__ == '__main__':
    df = fetch()
    print(df.head())
