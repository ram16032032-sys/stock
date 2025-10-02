
"""preprocessing.py

Creates simple lag features and splits into train/test sets.
Saves X_train, X_test, y_train, y_test as CSV for transparency.
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

def create_features(df, lags=5):
    df = df.sort_values('Date').reset_index(drop=True)
    for lag in range(1, lags+1):
        df[f'lag_{lag}'] = df['Close'].shift(lag)
    df['returns'] = df['Close'].pct_change()
    df = df.dropna().reset_index(drop=True)
    features = [c for c in df.columns if c.startswith('lag_') or c=='returns']
    X = df[features]
    y = df['Close']
    return X, y, df

def train_test_split_time_series(X, y, test_size=0.2):
    n = len(X)
    split = int(n*(1-test_size))
    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]
    return X_train, X_test, y_train, y_test

if __name__ == '__main__':
    import data_fetcher
    df = data_fetcher.fetch()
    X, y, full = create_features(df)
    X_train, X_test, y_train, y_test = train_test_split_time_series(X,y)
    X_train.to_csv('X_train.csv', index=False)
    X_test.to_csv('X_test.csv', index=False)
    y_train.to_csv('y_train.csv', index=False)
    y_test.to_csv('y_test.csv', index=False)
    print('Saved train/test CSVs. Shapes:', X_train.shape, X_test.shape)
