from pydantic import BaseModel
from typing import List
from dtos.weather_dto import WeatherDTO

class DashboardStatsDTO(BaseModel):
    average_yield: float
    total_activities: int
    total_scans: int

class DashboardResponseDTO(BaseModel):
    weather: List[WeatherDTO]
    stats: DashboardStatsDTO
