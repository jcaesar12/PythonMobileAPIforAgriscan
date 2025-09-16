# services/dashboard_service.py
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from datetime import datetime
import requests

from models import CropProductionData, AgriculturalActivity, ImageScan
from dtos.dashboard_dtos import DashboardStatsDTO
from dtos.weather_dto import WeatherDTO

# URL of your own weather endpoint
WEATHER_ENDPOINT = "http://localhost:8000/weather"  # adjust host/port as needed

def get_farm_summary_stats(db: Session) -> DashboardStatsDTO:
    """
    Computes farm stats for current month.
    - Average yield from CropProductionData
    - Total agricultural activities
    - Total scans
    """
    current_month = datetime.now().month
    current_year = datetime.now().year

    # Average yield
    avg_yield = db.query(func.avg(CropProductionData.Yield))\
        .filter(
            extract('month', CropProductionData.CreatedOn) == current_month,
            extract('year', CropProductionData.CreatedOn) == current_year
        ).scalar() or 0.0

    # Total activities
    total_activities = db.query(func.count(AgriculturalActivity.id))\
        .filter(
            extract('month', AgriculturalActivity.CreatedOn) == current_month,
            extract('year', AgriculturalActivity.CreatedOn) == current_year
        ).scalar() or 0

    # Total scans
    total_scans = db.query(func.count(ImageScan.id))\
        .filter(
            extract('month', ImageScan.CreatedOn) == current_month,
            extract('year', ImageScan.CreatedOn) == current_year
        ).scalar() or 0

    return DashboardStatsDTO(
        average_yield=float(avg_yield),
        total_activities=total_activities,
        total_scans=total_scans
    )


def get_weather_data() -> list[WeatherDTO]:
    """
    Calls the weather_controller's /weather endpoint
    and maps the result into WeatherDTO objects.
    """
    try:
        r = requests.get(WEATHER_ENDPOINT, timeout=10)
        data = r.json()
        if r.status_code != 200 or "weather" not in data:
            return []

        return [
            WeatherDTO(
                name=item["name"],
                temperature=item["temperature"],
                humidity=item["humidity"],
                wind_speed=item["wind_speed"],
                condition=item["condition"]
            )
            for item in data["weather"]
        ]
    except Exception:
        return []
