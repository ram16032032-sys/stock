
"""model_trainer.py

Train a RandomForestRegressor on lag features and save model.joblib.
"""
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import pandas as pd
import os

from preprocessing import create_features, train_test_split_time_series
import data_fetcher

MODEL_PATH = 'model.joblib'

def train(symbol='AAPL'):
    df = data_fetcher.fetch(symbol=symbol)
    X, y, full = create_features(df)
    X_train, X_test, y_train, y_test = train_test_split_time_series(X,y)
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    rmse = mean_squared_error(y_test, preds, squared=False)
    joblib.dump(model, MODEL_PATH)
    print(f'Trained model saved to {MODEL_PATH}. Test RMSE: {rmse:.4f}')
    return model

if __name__ == '__main__':
    train()
