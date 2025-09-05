import requests
from datetime import datetime, timedelta

# Default fallback location: Pokhara, Nepal
DEFAULT_LAT = 28.2096
DEFAULT_LON = 83.9856

def get_climate_data(lat: float, lon: float):
    # Use yesterday's date for better chance of data
    yesterday = (datetime.utcnow() - timedelta(days=1)).strftime('%Y%m%d')

    def fetch_data(latitude, longitude):
        url = (
            f"https://power.larc.nasa.gov/api/temporal/daily/point?"
            f"parameters=T2M,WS2M,PRECTOTCORR,RH2M,ALLSKY_SFC_SW_DWN"
            f"&community=AG"
            f"&longitude={longitude}&latitude={latitude}"
            f"&start={yesterday}&end={yesterday}"
            f"&format=JSON"
        )

        print("📡 NASA URL:", url)

        try:
            response = requests.get(url)
            data = response.json()
            print("📦 NASA RAW:", data)

            parameters = data["properties"]["parameter"]

            values = {
                "temperature": parameters["T2M"][yesterday],
                "humidity": parameters["RH2M"][yesterday],
                "precipitation": parameters["PRECTOTCORR"][yesterday],
                "wind_speed": parameters["WS2M"][yesterday],
                "solar_radiation": parameters["ALLSKY_SFC_SW_DWN"][yesterday],
            }

            return values

        except Exception as e:
            print("❌ NASA API ERROR:", e)
            return None

    # First try with user coordinates
    values = fetch_data(lat, lon)

    # If any value is -999 or failed, retry with fallback
    if not values or any(v == -999 for v in values.values()):
        print("⚠️ Invalid or missing data. Retrying with fallback coordinates (Pokhara)...")
        values = fetch_data(DEFAULT_LAT, DEFAULT_LON)

    # If fallback still fails, return dummy values
    if not values or any(v == -999 for v in values.values()):
        print("⚠️ NASA data unavailable. Using dummy values.")
        values = {
            "temperature": 13.7,
            "humidity": 58.2,
            "precipitation": 2.5,
            "wind_speed": 2.9,
            "solar_radiation": 17.1
        }

    return values
