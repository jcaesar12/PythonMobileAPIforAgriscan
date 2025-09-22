# dtos/carbontracker_dtos.py

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import date

# ---------------- DASHBOARD METRICS ----------------
class DashboardMetricsDTO(BaseModel):
    carbon_saved: float
    reduction_rate: float
    eco_score: int

# ---------------- PAST ACTIVITIES ----------------
class PastActivityDTO(BaseModel):
    activity_name: str
    activity_date: str  # formatted "YYYY-MM-DD"
    carbon_amount: float
    deficit: float
    dot_color: str

# ---------------- ADD ACTIVITY ----------------
class AddActivityDTO(BaseModel):
    activity_id: int
    activity_date: date
    notes: Optional[str] = ""

class AddActivityResponseDTO(BaseModel):
    id: int
    activity_name: str
    carbon_amount: float
    activity_date: str

# ---------------- CALCULATE CARBON IMPACT ----------------
class CarbonImpactDTO(BaseModel):
    activity_id: int
    carbon_amount: float

class SyncCarbonFootprintDTO(BaseModel):
    id: int
    farmer_id: int
    activity_id: int
    emission_type: str
    carbon_amount: float
    activity_date: date
    notes: Optional[str] = ""

class SyncResponseDTO(BaseModel):
    success: bool
    synced_count: int
    failed_ids: List[int] = []
    message: Optional[str] = None