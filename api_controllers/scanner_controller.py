# C:\Users\gp\Agriscan_Mobile_API\api_controllers\scanner_controller.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from dtos.scanner_dtos import ImageScanCreateDTO, RecentScansDTO, ImageScanDTO
from services.scanner_service import ScannerService
from database import get_db  # assuming your SessionLocal dependency

router = APIRouter(prefix="/scanner", tags=["Disease Scanner"])

@router.post("/upload", response_model=ImageScanDTO)
def upload_scan(scan: ImageScanCreateDTO, db: Session = Depends(get_db)):
    service = ScannerService(db)
    new_scan = service.create_scan(scan)
    return new_scan

@router.get("/recent/{farmer_id}", response_model=RecentScansDTO)
def recent_scans(farmer_id: int, db: Session = Depends(get_db)):
    service = ScannerService(db)
    scans = service.get_recent_scans(farmer_id)
    return {"scans": scans}
