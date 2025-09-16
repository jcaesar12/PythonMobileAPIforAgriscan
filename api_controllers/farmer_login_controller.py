# api_controllers/farmer_login_controller.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from dtos.farmer_login_dtos import FarmerLoginDTO, FarmerLoginResponseDTO
from services.farmer_login_service import FarmerLoginService
from database import get_db  # Your SQLAlchemy session dependency

router = APIRouter(
    prefix="/auth",
    tags=["Farmer Login"]
)

# ---------------- LOGIN ----------------
@router.post("/login", response_model=FarmerLoginResponseDTO)
def login_farmer(login_data: FarmerLoginDTO, db: Session = Depends(get_db)):
    service = FarmerLoginService(db)
    result = service.login(login_data)
    if not result.success:
        raise HTTPException(status_code=401, detail=result.message)
    return result

# ---------------- GET FARMER BY ID ----------------
@router.get("/farmer/{farmer_id}", response_model=FarmerLoginResponseDTO)
def get_farmer(farmer_id: int, db: Session = Depends(get_db)):
    service = FarmerLoginService(db)
    result = service.get_farmer_by_id(farmer_id)
    if not result.success:
        raise HTTPException(status_code=404, detail=result.message)
    return result
