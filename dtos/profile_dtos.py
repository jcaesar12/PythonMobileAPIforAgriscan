# dtos/profile_dtos.py

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import date, datetime

# ---------------- PROFILE ----------------
class ProfileDTO(BaseModel):
    FullName: str
    IDNumber: str
    Gender: Optional[str]
    County: Optional[str]
    SubCounty: Optional[str]
    Username: str

class UpdateProfileDTO(BaseModel):
    FirstName: Optional[str]
    Middlename: Optional[str]
    Surname: Optional[str]
    SexId: Optional[int]
    VillageId: Optional[int]
    NationalId: Optional[str]

# ---------------- PASSWORD ----------------
class ChangePasswordDTO(BaseModel):
    CurrentPassword: str
    NewPassword: str

class ChangePasswordResponseDTO(BaseModel):
    success: bool
    message: str

# ---------------- FINANCIAL ----------------
class FinancialSummaryDTO(BaseModel):
    Income: float
    Expenses: float
    Balance: float

class FinancialEntryDTO(BaseModel):
    Category: str
    EntryDate: date
    Amount: float
    EntryType: str

class AddFinancialEntryDTO(BaseModel):
    EntryType: str
    Category: str
    Amount: float
    EntryDate: Optional[date]
    Notes: Optional[str]

# ---------------- CROP YIELDS ----------------
class YieldDTO(BaseModel):
    CropId: int
    Quantity: float
    Date: datetime
    Change: float  # percentage change vs previous month

class RecordYieldDTO(BaseModel):
    CropId: int
    Quantity: float
    RecordDate: date
