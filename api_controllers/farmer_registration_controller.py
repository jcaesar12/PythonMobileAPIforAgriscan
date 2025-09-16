# api_controllers/farmer_registration_controller.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dtos.farmer_registration_dtos import FarmerRegistrationDTO, FarmerResponseDTO
from services.farmer_registration_service import register_farmer, get_system_code_id
from database import get_db  # Your SQLAlchemy session dependency

router = APIRouter(
    prefix="/farmer",
    tags=["Farmer Registration"]
)

# ---------------- REGISTER FARMER ----------------
@router.post("/register", response_model=FarmerResponseDTO)
def create_farmer(farmer_data: FarmerRegistrationDTO, db: Session = Depends(get_db)):
    try:
        farmer = register_farmer(db, farmer_data)
        return farmer
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal server error")
