from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from services.system_code_service import get_all_system_codes, get_system_codes_by_type

router = APIRouter()

@router.get("/systemcodes")
def fetch_all_system_codes(db: Session = Depends(get_db)):
    """
    Returns all system code details from SystemCodeDetails table.
    """
    return {"system_codes": get_all_system_codes(db)}

@router.get("/systemcodes/{code_type}")
def fetch_system_codes_by_type(code_type: str, db: Session = Depends(get_db)):
    """
    Returns system codes filtered by a specific code_type.
    Example: GET /systemcodes/Sex
    """
    return {"system_codes": get_system_codes_by_type(db, code_type)}
