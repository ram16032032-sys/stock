
import joblib
import os

def save_model(model, path='model.joblib'):
    joblib.dump(model, path)

def load_model(path='model.joblib'):
    if os.path.exists(path):
        return joblib.load(path)
    return None
