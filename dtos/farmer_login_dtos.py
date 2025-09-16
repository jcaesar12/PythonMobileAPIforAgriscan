from pydantic import BaseModel, Field
from typing import Optional

# ---------------- INPUT DTO ----------------
class FarmerLoginDTO(BaseModel):
    username: str = Field(..., description="Username of the farmer")
    password: str = Field(..., description="Password of the farmer")


# ---------------- OUTPUT DTO ----------------
class FarmerLoginResponseDTO(BaseModel):
    success: bool
    message: str
    farmer_id: Optional[int] = None
    full_name: Optional[str] = None
    role: Optional[str] = None  # optional: Admin, FieldOfficer, Farmer
