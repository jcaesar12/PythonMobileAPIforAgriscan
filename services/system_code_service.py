from sqlalchemy.orm import Session
from models import SystemCodeDetail
from dtos.system_code_dto import SystemCodeDTO

def get_all_system_codes(db: Session) -> list[SystemCodeDTO]:
    """
    Fetch all system code details from the database and return as DTO list.
    """
    codes = db.query(SystemCodeDetail).all()
    return [
        SystemCodeDTO(
            id=code.id,
            code_type=code.code_type,
            code_value=code.code_value,
            description=code.description
        )
        for code in codes
    ]


def get_system_codes_by_type(db: Session, code_type: str) -> list[SystemCodeDTO]:
    """
    Fetch system code details by code_type (e.g. 'Sex', 'EducationLevel').
    """
    codes = db.query(SystemCodeDetail).filter_by(code_type=code_type).all()
    return [
        SystemCodeDTO(
            id=code.id,
            code_type=code.code_type,
            code_value=code.code_value,
            description=code.description
        )
        for code in codes
    ]
