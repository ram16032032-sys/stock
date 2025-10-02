
# Stock Price Prediction - Full Project (Minimal, Reconstructable)

This is a minimal end-to-end stock price prediction project scaffold:
- `data_fetcher.py` — downloads data from yfinance if available, otherwise reads `data/sample_stock.csv`.
- `preprocessing.py` — prepares features and train/test splits.
- `model_trainer.py` — trains a RandomForestRegressor and saves the model (`model.joblib`).
- `predict_api.py` — lightweight Flask API exposing `/predict` endpoint.
- `frontend/index.html` — simple UI to query the API.
- `Dockerfile` — containerize the Flask app.
- `requirements.txt` — Python dependencies.

**Notes**
- This project uses a small synthetic sample dataset (`data/sample_stock.csv`) to let you run the pipeline offline.
- Replace the data fetching logic in `data_fetcher.py` to point to real data (yfinance / AlphaVantage) if you want real stock history.
- To run locally:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python model_trainer.py   # trains model using sample data and writes model.joblib
python predict_api.py     # starts the API on http://127.0.0.1:5000
# Open frontend/index.html in a browser and use the simple UI to query the API.
```
