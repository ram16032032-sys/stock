import streamlit as st
import joblib
import numpy as np
from preprocessing import create_features

st.title("Stock Price Predictor")

# Input lag values
lags = st.text_input("Enter 5 lag values (comma separated)", "101,100,99,98,97")
if st.button("Predict"):
    try:
        lag_values = np.array([float(x) for x in lags.split(',')]).reshape(1,-1)
        model = joblib.load("model.joblib")
        pred = model.predict(lag_values)[0]
        st.success(f"Predicted Close Price: {pred:.2f}")
    except Exception as e:
        st.error(f"Error: {e}")
