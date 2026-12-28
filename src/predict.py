import joblib
import pandas as pd

_model = joblib.load("models/model.pkl")
_label_encoder = joblib.load("models/label_encoder.pkl")

FEATURES_ORDER = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]

def predict_top_crops(features: dict, top_k: int = 5) -> list[tuple[str, float]]:
    X = pd.DataFrame([features], columns=FEATURES_ORDER)
    probabilities = _model.predict_proba(X)[0]

    # Indices triés par probabilité décroissante, on garde les k premiers
    top_indices = probabilities.argsort()[::-1][:top_k]
    crop_names = _label_encoder.inverse_transform(top_indices)

    return [(crop, float(probabilities[i])) for crop, i in zip(crop_names, top_indices)]