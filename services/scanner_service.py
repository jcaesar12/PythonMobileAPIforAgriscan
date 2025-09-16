# C:\Users\gp\Agriscan_Mobile_API\services\scanner_service.py
from sqlalchemy.orm import Session
from models import ImageScan
from dtos.scanner_dtos import ImageScanCreateDTO

class ScannerService:
    def __init__(self, db: Session):
        self.db = db

    def create_scan(self, scan_data: ImageScanCreateDTO):
        new_scan = ImageScan(
            FarmerRegistrationId=scan_data.farmer_id,
            CropTypeId=scan_data.crop_type_id,
            DiagnosisDescription=scan_data.diagnosis_description,
            ImageMetaData=scan_data.image_metadata,
            Geolocation=scan_data.geolocation,
            DeviceTypeId=scan_data.device_type_id,
            DiagnosisResult=scan_data.diagnosis_result,
            RecommendedAction=scan_data.recommended_action,
            ConfidenceScore=scan_data.confidence_score
        )
        self.db.add(new_scan)
        self.db.commit()
        self.db.refresh(new_scan)
        return new_scan

    def get_recent_scans(self, farmer_id: int, limit: int = 10):
        return (
            self.db.query(ImageScan)
            .filter(ImageScan.FarmerRegistrationId == farmer_id)
            .order_by(ImageScan.CreatedOn.desc())
            .limit(limit)
            .all()
        )
