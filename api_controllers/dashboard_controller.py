from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.dashboard_service import get_farm_summary_stats, get_weather_data
from dtos.dashboard_dtos import DashboardResponseDTO

router = APIRouter()

@router.get("/dashboard", response_model=DashboardResponseDTO)
def get_dashboard_data(db: Session = Depends(get_db)):
    """
    Returns:
      - Weather data for fixed locations
      - Farm stats for the current month
    """
    weather = get_weather_data()
    stats = get_farm_summary_stats(db)
    return {"weather": weather, "stats": stats}
