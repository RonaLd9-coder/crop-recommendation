from fastapi import FastAPI, HTTPException
from api.schemas import CropInput, CropOutput
from src.predict import predict_crop

app = FastAPI(
    title="Crop Recommendation API",
    description="Recommande la culture la plus adaptée selon les caractéristiques du sol et du climat",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "Crop Recommendation API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=CropOutput)
def predict(input_data: CropInput):
    try:
        crop, confidence = predict_crop(input_data.model_dump())
        return CropOutput(recommended_crop=crop, confidence=confidence)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))