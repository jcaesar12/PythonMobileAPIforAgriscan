# dtos/farmer_registration_dtos.py

from pydantic import BaseModel, Field
from datetime import date
from typing import Optional

# ---------------- INPUT DTO FOR REGISTRATION ----------------
class FarmerRegistrationDTO(BaseModel):
    first_name: str
    middle_name: Optional[str] = None
    surname: str
    username: str
    password: str
    gender: str  # will map to SexId
    dob: date
    village_id: int
    marital_status: str
    education_level: str
    household_size: Optional[int] = None
    disability_status: str
    primary_occupation: str
    other_primary_occupation: Optional[str] = None
    secondary_occupation: str
    other_secondary_occupation: Optional[str] = None
    annual_income_bracket: str
    credit_access: Optional[int] = None
    members_cooperative: Optional[int] = None
    farmer_cooperative: str
    insurance_access: str
    national_id: str
    data_sharing_consent: Optional[bool] = False

# ---------------- OUTPUT DTO AFTER REGISTRATION ----------------
class FarmerResponseDTO(BaseModel):
    id: int
    full_name: str
    username: str
    village_id: int
    sex_id: int
    dob: date
    marital_status_id: int
    education_level_id: int
    national_id: str
