# api_controllers/carbontracker_controller.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from services.carbontracker_service import CarbonTrackerService
from dtos.carbontracker_dtos import (
    DashboardMetricsDTO, PastActivityDTO, AddActivityDTO, AddActivityResponseDTO, CarbonImpactDTO,
    SyncCarbonFootprintDTO
)
from database import get_db  # Assuming you have a dependency to provide DB session

router = APIRouter(
    prefix="/carbon-tracker",
    tags=["Carbon Tracker"]
)

# ---------------- DASHBOARD METRICS ----------------
@router.get("/dashboard/{farmer_id}", response_model=DashboardMetricsDTO)
def get_dashboard_metrics(farmer_id: int, db: Session = Depends(get_db)):
    service = CarbonTrackerService(db)
    return service.get_dashboard_metrics(farmer_id)

# ---------------- PAST ACTIVITIES ----------------
@router.get("/past-activities/{farmer_id}", response_model=List[PastActivityDTO])
def get_past_activities(farmer_id: int, db: Session = Depends(get_db)):
    service = CarbonTrackerService(db)
    return service.get_past_activities(farmer_id)

# ---------------- ADD ACTIVITY ----------------
@router.post("/add-activity/{farmer_id}", response_model=AddActivityResponseDTO)
def add_activity(farmer_id: int, data: AddActivityDTO, db: Session = Depends(get_db)):
    service = CarbonTrackerService(db)
    try:
        return service.add_activity(farmer_id, data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

# ---------------- CALCULATE CARBON IMPACT ----------------
@router.get("/calculate-impact/{activity_id}", response_model=CarbonImpactDTO)
def calculate_carbon_impact(activity_id: int, db: Session = Depends(get_db)):
    service = CarbonTrackerService(db)
    try:
        carbon_amount = service.calculate_carbon_impact(activity_id)
        return CarbonImpactDTO(activity_id=activity_id, carbon_amount=carbon_amount)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/sync/{farmer_id}")
def sync_activities(farmer_id: int, data: List[SyncCarbonFootprintDTO], db: Session = Depends(get_db)):
    service = CarbonTrackerService(db)
    return service.sync_activities(farmer_id, data)

