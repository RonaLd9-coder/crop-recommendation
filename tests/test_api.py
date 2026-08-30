from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_predict_rice():
    payload = {
        "N": 90, "P": 42, "K": 43,
        "temperature": 20.87, "humidity": 82.0,
        "ph": 6.5, "rainfall": 202.9
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "recommended_crop" in data
    assert 0 <= data["confidence"] <= 1

def test_predict_invalid_ph():
    payload = {
        "N": 90, "P": 42, "K": 43,
        "temperature": 20.87, "humidity": 82.0,
        "ph": 50,  # invalide, hors bornes
        "rainfall": 202.9
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422  # erreur de validation Pydantic