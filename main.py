from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import pandas as pd
import numpy as np

# 1. สร้าง Instance ของ FastAPI
app = FastAPI(
    title="Legendary Pokémon Predictor API",
    description="API for predicting if a Pokémon is legendary based on its stats.",
    version="1.0.0"
)

# 2. โหลด Model และ Scaler ขึ้นมาไว้ใน Memory ตอนเริ่มรันเซิร์ฟเวอร์
try:
    model = joblib.load("models/legendary_model.pkl")
    scaler = joblib.load("models/feature_scaler.pkl")
except Exception as e:
    raise RuntimeError(f"Failed to load model or scaler. Error: {e}")

# 3. กำหนดหน้าตาของ Input (Data Validation ด้วย Pydantic)
class PokemonFeatures(BaseModel):
    hp: int
    attack: int
    defense: int
    special_attack: int  # ใช้ underscore ใน python
    special_defense: int
    speed: int
    total_points: int
    base_experience: int
    height: int
    weight: int

    class Config:
        # ตัวอย่าง Input เพื่อให้พี่บิ๊กเทสต์ง่ายๆ ใน Swagger UI
        schema_extra = {
            "example": {
                "hp": 106, "attack": 110, "defense": 90,
                "special_attack": 154, "special_defense": 90, "speed": 130,
                "total_points": 680, "base_experience": 306, "height": 20, "weight": 1220
            }
        }

# 4. สร้าง POST Endpoint ตามโจทย์สั่ง
@app.post("/predict_legendary")
async def predict_legendary(features: PokemonFeatures):
    try:
        # แปลง Input ให้เป็น DataFrame เพื่อให้ชื่อคอลัมน์ตรงกับตอนเทรนเป๊ะๆ
        input_dict = features.dict()
        # เปลี่ยน underscore กลับเป็นขีด (ตามที่โมเดลรู้จัก)
        input_dict['special-attack'] = input_dict.pop('special_attack')
        input_dict['special-defense'] = input_dict.pop('special_defense')
        
        # จัดเรียงคอลัมน์ให้ตรงกับตอนเทรน
        feature_order = ['hp', 'attack', 'defense', 'special-attack', 'special-defense', 
                         'speed', 'total_points', 'base_experience', 'height', 'weight']
        input_df = pd.DataFrame([input_dict], columns=feature_order)
        
        # Scale ข้อมูล
        scaled_features = scaler.transform(input_df)
        
        # Predict และดึงค่าความมั่นใจ (Confidence Score / Probability)
        prediction = model.predict(scaled_features)[0]
        probabilities = model.predict_proba(scaled_features)[0]
        confidence_score = float(probabilities[1]) # โอกาสที่จะเป็นตัวตำนาน (Class 1)
        
        return {
            "prediction": int(prediction),
            "is_legendary": bool(prediction == 1),
            "confidence_score": round(confidence_score, 4),
            "message": "It's a Legendary Pokémon!" if prediction == 1 else "It's a Normal Pokémon."
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Health check endpoint (แถมให้ดูโปร)
@app.get("/")
def read_root():
    return {"status": "API is up and running. Send a POST request to /predict_legendary."}