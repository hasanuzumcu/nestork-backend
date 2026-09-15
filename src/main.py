"""
EmlakAI - FastAPI Backend
Çalıştırmak için: uvicorn src.main:app --reload
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.predict import predict_price

app = FastAPI(title="EmlakAI API", version="0.1.0")

# CORS ayarı - Flutter uygulamasının API'ye erişebilmesi için
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # geliştirme aşamasında hepsine izin veriyoruz
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PropertyInput(BaseModel):
    province: str
    district: str | None = None
    net_m2: int
    rooms: int
    bathrooms: int
    building_age: int
    floor: int
    total_floors: int
    has_balcony: int
    has_parking: int
    has_elevator: int
    in_site: int


@app.get("/")
def read_root():
    return {"message": "EmlakAI API çalışıyor"}


@app.post("/predict")
def predict(input_data: PropertyInput):
    try:
        result = predict_price(input_data.dict())
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))