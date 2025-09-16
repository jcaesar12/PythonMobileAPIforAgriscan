# C:\Users\gp\Agriscan_Mobile_API\dtos\scanner_dtos.py
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

# DTO for uploading a new scan
class ImageScanCreateDTO(BaseModel):
    farmer_id: int
    crop_type_id: int
    diagnosis_description: Optional[str] = None
    image_metadata: Optional[dict] = None
    geolocation: Optional[str] = None
    device_type_id: Optional[int] = None
    diagnosis_result: Optional[str] = None
    recommended_action: Optional[str] = None
    confidence_score: Optional[float] = None

# DTO for returning scan history
class ImageScanDTO(BaseModel):
    id: int
    crop_type_id: int
    diagnosis_result: Optional[str]
    confidence_score: Optional[float]
    diagnosis_description: Optional[str]
    recommended_action: Optional[str]
    created_on: datetime

    class Config:
        orm_mode = True

# DTO for scan summary list
class RecentScansDTO(BaseModel):
    scans: List[ImageScanDTO]
