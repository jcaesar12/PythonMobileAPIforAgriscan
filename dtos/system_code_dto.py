from pydantic import BaseModel
from typing import List

class SystemCodeDTO(BaseModel):
    id: int
    code_type: str
    code_value: str
    description: str

class SystemCodeResponse(BaseModel):
    system_codes: List[SystemCodeDTO]
