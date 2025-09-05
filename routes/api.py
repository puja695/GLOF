from fastapi import APIRouter
from utils.nasa_api import get_climate_data
import pickle
import pandas as pd
import os

router = APIRouter()
model_path = os.path.join("models", "glof_model.pkl")
model = pickle.load(open(model_path, "rb"))

@router.get("/predict-risk")
def predict_risk(lat: float, lon: float):
    try:
        # 🔁 Use NASA API to get real climate data
        climate_data = get_climate_data(lat, lon)

        # ✅ Extract only the feature(s) your model was trained on
        # For example: only temperature
        input_data = {
            "temperature": climate_data["temperature"]  # Adjust this key
        }

        df = pd.DataFrame([input_data])

        prediction = model.predict(df)[0]
        risk = "HIGH" if prediction == 1 else "LOW"

        return {
            "latitude": lat,
            "longitude": lon,
            "risk": risk,
            "details": climate_data
        }

    except Exception as e:
        print("Error during prediction:", e)
        return {"error": str(e)}
