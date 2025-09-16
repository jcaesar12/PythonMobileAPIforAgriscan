# services/farmer_registration_service.py

from sqlalchemy.orm import Session
from models import FarmerRegistration, SystemCodeDetail, Village
from passlib.hash import bcrypt
from dtos.farmer_registration_dtos import FarmerRegistrationDTO, FarmerResponseDTO

def get_system_code_id(db: Session, code_type: str, code_value: str) -> int:
    """Fetch the id for a given code_type and code_value."""
    code = db.query(SystemCodeDetail).filter_by(code_type=code_type, code_value=code_value).first()
    if not code:
        raise ValueError(f"{code_type} value '{code_value}' not found in system codes")
    return code.id


def register_farmer(db: Session, farmer_data: FarmerRegistrationDTO) -> FarmerResponseDTO:
    """
    Registers a new farmer using FarmerRegistrationDTO.
    Returns FarmerResponseDTO with key info.
    """
    # Map string inputs to SystemCodeDetails IDs
    sex_id = get_system_code_id(db, "Sex", farmer_data.gender)
    marital_status_id = get_system_code_id(db, "MaritalStatus", farmer_data.marital_status)
    education_level_id = get_system_code_id(db, "EducationLevel", farmer_data.education_level)
    disability_id = get_system_code_id(db, "DisabilityStatus", farmer_data.disability_status)
    primary_occupation_id = get_system_code_id(db, "PrimaryOccupation", farmer_data.primary_occupation)
    secondary_occupation_id = get_system_code_id(db, "SecondaryOccupation", farmer_data.secondary_occupation)
    income_bracket_id = get_system_code_id(db, "AnnualIncomeBracket", farmer_data.annual_income_bracket)
    cooperative_id = get_system_code_id(db, "FarmerCooperative", farmer_data.farmer_cooperative)
    insurance_id = get_system_code_id(db, "InsuranceAccess", farmer_data.insurance_access)

    # Hash the password
    hashed_password = bcrypt.hash(farmer_data.password)

    # Create FarmerRegistration record
    farmer = FarmerRegistration(
        FirstName=farmer_data.first_name,
        Middlename=farmer_data.middle_name,
        Surname=farmer_data.surname,
        username=farmer_data.username,
        password=hashed_password,
        VillageId=farmer_data.village_id,
        SexId=sex_id,
        DOB=farmer_data.dob,
        MaritalStatusId=marital_status_id,
        EducationLevelId=education_level_id,
        HouseholdSize=farmer_data.household_size,
        DisabilityStatusId=disability_id,
        PrimaryOccupationId=primary_occupation_id,
        OtherPrimaryOccupation=farmer_data.other_primary_occupation,
        SecondaryOccupationId=secondary_occupation_id,
        OtherSecondaryOccupation=farmer_data.other_secondary_occupation,
        AnnualIncomeBracketId=income_bracket_id,
        CreditAccessId=farmer_data.credit_access,
        MembersFarmerCooperative=farmer_data.members_cooperative,
        FarmerCooperativeId=cooperative_id,
        InsuranceAccessCurrentlyId=insurance_id,
        NationalId=farmer_data.national_id,
        DataUseSharingConsent=farmer_data.data_sharing_consent
    )

    db.add(farmer)
    db.commit()
    db.refresh(farmer)

    return FarmerResponseDTO(
        id=farmer.id,
        full_name=f"{farmer.FirstName} {farmer.Middlename or ''} {farmer.Surname}",
        username=farmer.username,
        village_id=farmer.VillageId,
        sex_id=farmer.SexId,
        dob=farmer.DOB,
        marital_status_id=farmer.MaritalStatusId,
        education_level_id=farmer.EducationLevelId,
        national_id=farmer.NationalId
    )
