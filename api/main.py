from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from api.schemas import CropInput, CropOutput, CropScore
from src.predict import predict_top_crops

# Point d'entrée de l'API de recommandation de cultures

app = FastAPI(
    title="Crop Recommendation API",
    description="Recommande la culture la plus adaptée selon les caractéristiques du sol et du climat",
    version="1.0.0"
)

@app.get("/", include_in_schema=False)
def root():
    return FileResponse("frontend/index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=CropOutput)
def predict(input_data: CropInput):
    try:
        top = predict_top_crops(input_data.model_dump(), top_k=5)
        best_crop, best_probability = top[0]
        return CropOutput(
            recommended_crop=best_crop,
            confidence=best_probability,
            top_predictions=[CropScore(crop=c, probability=p) for c, p in top],
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))