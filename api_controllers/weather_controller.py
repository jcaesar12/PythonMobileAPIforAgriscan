# api_controllers\weather_controller.py

from fastapi import APIRouter
import requests

router = APIRouter()

API_KEY = "e3b643a600dbdb55bb9a0ce3c625fbbb"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

LOCATIONS = [
    {"name": "Nairobi", "lat": -1.286389, "lon": 36.817223},
    {"name": "Mombasa", "lat": -4.043477, "lon": 39.668206},
    {"name": "Kisumu", "lat": -0.091702, "lon": 34.767956},
    {"name": "Taita Taveta", "lat": -3.402184, "lon": 38.365063},
    {"name": "Nyeri", "lat": -0.420130, "lon": 36.947590},
    {"name": "Meru", "lat": 0.046337, "lon": 37.655875},
    {"name": "Kakamega", "lat": 0.282731, "lon": 34.751863},
]


@router.get("/weather")
def get_weather():
    """
    Returns current weather for 7 fixed Kenyan locations.
    """
    results = []

    for loc in LOCATIONS:
        params = {
            "lat": loc["lat"],
            "lon": loc["lon"],
            "appid": API_KEY,
            "units": "metric"
        }

        try:
            r = requests.get(BASE_URL, params=params, timeout=10)
            data = r.json()

            if r.status_code != 200:
                results.append({"name": loc["name"], "error": data.get("message", "Unknown error")})
                continue

            results.append({
                "name": loc["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"],
                "condition": data["weather"][0]["description"]
            })

        except Exception as e:
            results.append({"name": loc["name"], "error": str(e)})

    return {"weather": results}
