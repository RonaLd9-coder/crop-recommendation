import joblib
import pandas as pd

_model = joblib.load("models/model.pkl")
_label_encoder = joblib.load("models/label_encoder.pkl")

FEATURES_ORDER = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

def predict_crop(features: dict) -> tuple[str, float]:
    X = pd.DataFrame([features], columns=FEATURES_ORDER)
    probabilities = _model.predict_proba(X)[0]
    predicted_index = probabilities.argmax()
    crop_name = _label_encoder.inverse_transform([predicted_index])[0]
    confidence = float(probabilities[predicted_index])
    return crop_name, confidence