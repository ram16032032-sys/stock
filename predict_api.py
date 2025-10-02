
"""predict_api.py

Simple Flask API. POST /predict with JSON:
{
  "lags": [lag1, lag2, lag3, lag4, lag5]
}
or GET /predict?lags=101,100,99,98,97
"""
from flask import Flask, request, jsonify
import joblib
import numpy as np
import os

MODEL_PATH = 'model.joblib'
app = Flask(__name__)

def load_model():
    if not os.path.exists(MODEL_PATH):
        # try to train automatically if model missing
        from model_trainer import train
        print('Model not found. Training a new model...')
        train()
    model = joblib.load(MODEL_PATH)
    return model

model = load_model()

@app.route('/predict', methods=['GET','POST'])
def predict():
    if request.method == 'POST':
        data = request.get_json()
        lags = data.get('lags')
    else:
        lags = request.args.get('lags')
        if lags:
            lags = [float(x) for x in lags.split(',')]
    if not lags:
        return jsonify({'error':'Please provide "lags" in JSON body or query string.'}), 400
    X = np.array(lags).reshape(1, -1)
    pred = model.predict(X)[0]
    return jsonify({'prediction': float(pred)})

if __name__ == '__main__':
    app.run(debug=True)
