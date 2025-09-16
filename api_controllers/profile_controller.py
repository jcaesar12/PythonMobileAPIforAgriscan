# api_controllers/profile_controller.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from services.profile_service import ProfileService
from dtos.profile_dtos import (
    ProfileDTO, UpdateProfileDTO,
    ChangePasswordDTO, ChangePasswordResponseDTO,
    FinancialSummaryDTO, FinancialEntryDTO, AddFinancialEntryDTO,
    YieldDTO, RecordYieldDTO
)
from database import get_db  # Your DB session dependency

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

# ---------------- PROFILE ----------------
@router.get("/{farmer_id}", response_model=ProfileDTO)
def get_profile(farmer_id: int, db: Session = Depends(get_db)):
    service = ProfileService(db)
    profile = service.get_profile(farmer_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Profile not found")
    return profile

@router.put("/{farmer_id}")
def update_profile(farmer_id: int, data: UpdateProfileDTO, db: Session = Depends(get_db)):
    service = ProfileService(db)
    success = service.update_profile(farmer_id, data)
    if not success:
        raise HTTPException(status_code=404, detail="Profile not found")
    return {"success": success}

# ---------------- PASSWORD ----------------
@router.post("/change-password/{farmer_id}", response_model=ChangePasswordResponseDTO)
def change_password(farmer_id: int, data: ChangePasswordDTO, db: Session = Depends(get_db)):
    service = ProfileService(db)
    return service.change_password(farmer_id, data)

# ---------------- FINANCIAL ----------------
@router.get("/financial-summary/{farmer_id}", response_model=FinancialSummaryDTO)
def financial_summary(farmer_id: int, db: Session = Depends(get_db)):
    service = ProfileService(db)
    return service.get_financial_summary(farmer_id)

@router.get("/financial-entries/{farmer_id}", response_model=List[FinancialEntryDTO])
def financial_entries(farmer_id: int, db: Session = Depends(get_db)):
    service = ProfileService(db)
    return service.list_financial_entries(farmer_id)

@router.post("/add-financial-entry/{farmer_id}")
def add_financial_entry(farmer_id: int, data: AddFinancialEntryDTO, db: Session = Depends(get_db), created_by_id: int = None):
    if created_by_id is None:
        raise HTTPException(status_code=400, detail="CreatedById is required")
    service = ProfileService(db)
    success = service.add_financial_entry(farmer_id, data, created_by_id)
    return {"success": success}

# ---------------- CROP YIELDS ----------------
@router.get("/yields/{farmer_id}", response_model=List[YieldDTO])
def list_yields(farmer_id: int, db: Session = Depends(get_db)):
    service = ProfileService(db)
    return service.list_yields(farmer_id)

@router.post("/record-yield/{farmer_id}")
def record_yield(farmer_id: int, data: RecordYieldDTO, db: Session = Depends(get_db), created_by_id: int = None):
    if created_by_id is None:
        raise HTTPException(status_code=400, detail="CreatedById is required")
    service = ProfileService(db)
    success = service.record_yield(farmer_id, data, created_by_id)
    return {"success": success}
