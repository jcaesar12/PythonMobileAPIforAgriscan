# services/profile_service.py

from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from models import (
    FarmerRegistration, FinancialEntry, CropProductionData, SystemCodeDetail, Village, SubCounty, County
)
from dtos.profile_dtos import (
    ProfileDTO, UpdateProfileDTO, ChangePasswordDTO, ChangePasswordResponseDTO,
    FinancialSummaryDTO, FinancialEntryDTO, AddFinancialEntryDTO,
    YieldDTO, RecordYieldDTO
)

class ProfileService:
    def __init__(self, db: Session):
        self.db = db

    # ---------------- PROFILE ----------------
    def get_profile(self, farmer_id: int) -> ProfileDTO | None:
        profile = self.db.query(FarmerRegistration).filter_by(id=farmer_id).first()
        if not profile:
            return None
        return ProfileDTO(
            FullName=f"{profile.FirstName} {profile.Middlename or ''} {profile.Surname}",
            IDNumber=profile.NationalId,
            Gender=self.get_system_code_value("Sex", profile.SexId),
            County=self.get_county_name(profile),
            SubCounty=self.get_subcounty_name(profile),
            Username=profile.username
        )

    def update_profile(self, farmer_id: int, data: UpdateProfileDTO) -> bool:
        profile = self.db.query(FarmerRegistration).filter_by(id=farmer_id).first()
        if not profile:
            return False
        for key, value in data.dict(exclude_unset=True).items():
            if hasattr(profile, key):
                setattr(profile, key, value)
        profile.ModifiedOn = func.now()
        self.db.commit()
        return True

    # ---------------- PASSWORD ----------------
    def change_password(self, farmer_id: int, data: ChangePasswordDTO) -> ChangePasswordResponseDTO:
        profile = self.db.query(FarmerRegistration).filter_by(id=farmer_id).first()
        if not profile:
            return ChangePasswordResponseDTO(success=False, message="Farmer not found")
        if profile.password != data.CurrentPassword:
            return ChangePasswordResponseDTO(success=False, message="Current password incorrect")
        profile.password = data.NewPassword
        profile.ModifiedOn = func.now()
        self.db.commit()
        return ChangePasswordResponseDTO(success=True, message="Password updated successfully")

    # ---------------- FINANCIAL ----------------
    def get_financial_summary(self, farmer_id: int) -> FinancialSummaryDTO:
        income = self.db.query(func.sum(FinancialEntry.Amount)).filter_by(
            FarmerRegistrationId=farmer_id, EntryType="Income"
        ).scalar() or 0
        expenses = self.db.query(func.sum(FinancialEntry.Amount)).filter_by(
            FarmerRegistrationId=farmer_id, EntryType="Expense"
        ).scalar() or 0
        balance = income - expenses
        return FinancialSummaryDTO(
            Income=float(income),
            Expenses=float(expenses),
            Balance=float(balance)
        )

    def list_financial_entries(self, farmer_id: int) -> list[FinancialEntryDTO]:
        entries = self.db.query(FinancialEntry).filter_by(
            FarmerRegistrationId=farmer_id
        ).order_by(FinancialEntry.EntryDate.desc()).all()
        return [FinancialEntryDTO(
            Category=e.Category,
            EntryDate=e.EntryDate,
            Amount=float(e.Amount),
            EntryType=e.EntryType
        ) for e in entries]

    def add_financial_entry(self, farmer_id: int, entry_data: AddFinancialEntryDTO, created_by_id: int) -> bool:
        entry = FinancialEntry(
            FarmerRegistrationId=farmer_id,
            EntryType=entry_data.EntryType,
            Category=entry_data.Category,
            Amount=entry_data.Amount,
            EntryDate=entry_data.EntryDate or date.today(),
            Notes=entry_data.Notes,
            CreatedById=created_by_id
        )
        self.db.add(entry)
        self.db.commit()
        return True

    # ---------------- CROP YIELDS ----------------
    def list_yields(self, farmer_id: int) -> list[YieldDTO]:
        today = date.today()
        six_months_ago = date(today.year, today.month - 5 if today.month > 5 else 1, 1)
        yields = self.db.query(CropProductionData).filter(
            CropProductionData.FarmerRegistrationId == farmer_id,
            CropProductionData.CreatedOn >= six_months_ago
        ).order_by(CropProductionData.CreatedOn.desc()).all()
        return [YieldDTO(
            CropId=y.MainCropId,
            Quantity=float(y.YieldQuantityInKg),
            Date=y.CreatedOn
        ) for y in yields]

    def record_yield(self, farmer_id: int, data: RecordYieldDTO, created_by_id: int) -> bool:
        yield_entry = CropProductionData(
            FarmerRegistrationId=farmer_id,
            MainCropId=data.CropId,
            YieldQuantityInKg=data.Quantity,
            CreatedOn=data.RecordDate,
            CreatedById=created_by_id
        )
        self.db.add(yield_entry)
        self.db.commit()
        return True

    # ---------------- SYSTEM CODE UTILS ----------------
    def get_system_code_value(self, code_type: str, code_id: int) -> str | None:
        if not code_id:
            return None
        code = self.db.query(SystemCodeDetail).filter_by(id=code_id, code_type=code_type).first()
        return code.code_value if code else None

    def get_county_name(self, profile: FarmerRegistration) -> str | None:
        if hasattr(profile, "VillageId") and profile.VillageId:
            village = self.db.query(Village).filter_by(id=profile.VillageId).first()
            if village:
                sub = self.db.query(SubCounty).filter_by(id=village.sub_county_id).first()
                if sub:
                    county = self.db.query(County).filter_by(id=sub.county_id).first()
                    return county.name if county else None
        return None

    def get_subcounty_name(self, profile: FarmerRegistration) -> str | None:
        if hasattr(profile, "VillageId") and profile.VillageId:
            village = self.db.query(Village).filter_by(id=profile.VillageId).first()
            if village:
                sub = self.db.query(SubCounty).filter_by(id=village.sub_county_id).first()
                return sub.name if sub else None
        return None
