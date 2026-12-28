from pydantic import BaseModel, Field

class CropInput(BaseModel):
    N: float = Field(..., ge=0, le=200, description="Teneur en azote du sol")
    P: float = Field(..., ge=0, le=200, description="Teneur en phosphore du sol")
    K: float = Field(..., ge=0, le=250, description="Teneur en potassium du sol")
    temperature: float = Field(..., ge=-10, le=60, description="Température en °C")
    humidity: float = Field(..., ge=0, le=100, description="Humidité relative en %")
    ph: float = Field(..., ge=0, le=14, description="pH du sol")
    rainfall: float = Field(..., ge=0, le=500, description="Précipitations en mm")

class CropScore(BaseModel):
    crop: str
    probability: float

class CropOutput(BaseModel):
    recommended_crop: str
    confidence: float
    top_predictions: list[CropScore]