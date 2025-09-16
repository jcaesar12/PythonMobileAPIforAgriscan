from sqlalchemy.orm import Session
from models import FarmerRegistration
from passlib.hash import bcrypt
from dtos.farmer_login_dtos import FarmerLoginDTO, FarmerLoginResponseDTO

class FarmerLoginService:
    def __init__(self, db: Session):
        self.db = db

    def login(self, login_data: FarmerLoginDTO) -> FarmerLoginResponseDTO:
        """
        Authenticate farmer by username and password.
        Returns FarmerLoginResponseDTO.
        """
        farmer = self.db.query(FarmerRegistration).filter_by(username=login_data.username).first()

        if not farmer:
            return FarmerLoginResponseDTO(
                success=False,
                message="Username not found"
            )

        # Verify hashed password
        if not bcrypt.verify(login_data.password, farmer.password):
            return FarmerLoginResponseDTO(
                success=False,
                message="Incorrect password"
            )

        full_name = f"{farmer.FirstName} {farmer.Middlename or ''} {farmer.Surname}".strip()

        return FarmerLoginResponseDTO(
            success=True,
            message="Login successful",
            farmer_id=farmer.id,
            full_name=full_name,
            role="Farmer"  # could be dynamic if roles are added later
        )

    def get_farmer_by_id(self, farmer_id: int) -> FarmerLoginResponseDTO:
        """
        Fetch farmer basic info for frontend after login.
        """
        farmer = self.db.query(FarmerRegistration).filter_by(id=farmer_id).first()
        if not farmer:
            return FarmerLoginResponseDTO(success=False, message="Farmer not found")

        full_name = f"{farmer.FirstName} {farmer.Middlename or ''} {farmer.Surname}".strip()
        return FarmerLoginResponseDTO(
            success=True,
            message="Farmer found",
            farmer_id=farmer.id,
            full_name=full_name,
            role="Farmer"
        )
