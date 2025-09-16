# models.py
from sqlalchemy import (
    Column, Integer, String, Enum, Text, DECIMAL, Date, DateTime, ForeignKey,
    Boolean, LargeBinary, JSON, func, TIMESTAMP, SmallInteger
)
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


# ---------------- ACTIVITY SEASONS ----------------
class ActivitySeason(Base):
    __tablename__ = "activityseasons"
    id = Column(Integer, primary_key=True, autoincrement=True)
    activity_id = Column(Integer, ForeignKey("agriculturalactivities.id", ondelete="CASCADE"), nullable=False)
    season_id = Column(Integer, ForeignKey("seasons.id", ondelete="CASCADE"), nullable=False)
    recommended_time_of_day = Column(String(100))
    notes = Column(Text)


# ---------------- AGRICULTURAL ACTIVITIES ----------------
class AgriculturalActivity(Base):
    __tablename__ = "agriculturalactivities"
    id = Column(Integer, primary_key=True, autoincrement=True)
    ActivityName = Column(String(150), nullable=False)
    AvgCarbonEmissions = Column(DECIMAL(10,2))
    SequestrationPractices = Column(Text)
    BestTimeOfDay = Column(String(100))
    BestSeason = Column(String(100))
    OtherDetails = Column(Text)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime, server_default=func.now(), onupdate=func.now())
    CreatedById = Column(Integer, ForeignKey("farmerregistration.id"))
    ModifiedById = Column(Integer, ForeignKey("farmerregistration.id"))


# ---------------- CARBON FOOTPRINT ----------------
class CarbonFootprint(Base):
    __tablename__ = "carbonfootprint"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    ActivityId = Column(Integer, ForeignKey("agriculturalactivities.id"), nullable=False)
    EmissionType = Column(Enum("Emission","Sequestration"), nullable=False, server_default="Emission")
    CarbonAmount = Column(DECIMAL(10,2), nullable=False)
    MeasurementMethod = Column(String(100))
    ActivityDate = Column(Date, nullable=False)
    Notes = Column(Text)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime, server_default=func.now(), onupdate=func.now())
    CreatedById = Column(Integer, ForeignKey("farmerregistration.id"))
    ModifiedById = Column(Integer, ForeignKey("farmerregistration.id"))


# ---------------- COUNTY TABLE ----------------
class County(Base):
    __tablename__ = "countytbl"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), unique=True, nullable=False)


# ---------------- CROP PRODUCTION DATA ----------------
class CropProductionData(Base):
    __tablename__ = "cropproductiondata"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    MainCropId = Column(Integer)
    AcreagePerCrop = Column(DECIMAL(10,2))
    CropVarietyId = Column(Integer)
    PlantingSeasonId = Column(Integer)
    YieldQuantityInKg = Column(DECIMAL(10,2))
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer, ForeignKey("farmerregistration.id"))
    ModifiedById = Column(Integer, ForeignKey("farmerregistration.id"))


# ---------------- FARM PROFILE ----------------
class FarmProfile(Base):
    __tablename__ = "farmprofile"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    TotalFarmSize = Column(DECIMAL(10,2))
    LandTenureId = Column(Integer)
    IrrigationTypeId = Column(Integer)
    SoilTypeId = Column(Integer)
    WaterAccessId = Column(Integer)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer, ForeignKey("farmerregistration.id"))
    ModifiedById = Column(Integer, ForeignKey("farmerregistration.id"))


# ---------------- FARMER ACTIVITIES ----------------
class FarmerActivity(Base):
    __tablename__ = "farmeractivities"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    ActivityId = Column(Integer, ForeignKey("agriculturalactivities.id"), nullable=False)
    StartDate = Column(Date)
    EndDate = Column(Date)
    Notes = Column(Text)


# ---------------- FARMER REGISTRATION ----------------
class FarmerRegistration(Base):
    __tablename__ = "farmerregistration"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FirstName = Column(String(100))
    Middlename = Column(String(100))
    Surname = Column(String(100))
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    VillageId = Column(Integer)
    SexId = Column(Integer)
    DOB = Column(Date)
    MaritalStatusId = Column(Integer)
    EducationLevelId = Column(Integer)
    HouseholdSize = Column(Integer)
    DisabilityStatusId = Column(Integer)
    GPSCoordinates = Column(String(255))
    PrimaryOccupationId = Column(Integer)
    OtherPrimaryOccupation = Column(String(255))
    SecondaryOccupationId = Column(Integer)
    OtherSecondaryOccupation = Column(String(255))
    AnnualIncomeBracketId = Column(Integer)
    CreditAccessId = Column(Boolean)
    MembersFarmerCooperative = Column(Boolean)
    FarmerCooperativeId = Column(Integer)
    InsuranceAccessCurrentlyId = Column(Integer)
    NationalId = Column(String(50))
    IDPhoto = Column(LargeBinary)
    FarmerPhoto = Column(LargeBinary)
    DataUseSharingConsent = Column(Boolean)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer)
    ModifiedById = Column(Integer)


class ImageScan(Base):
    __tablename__ = "ImageScan"

    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("FarmerRegistration.id"), nullable=False)
    CropTypeId = Column(Integer, ForeignKey("CropType.id"), nullable=False)
    DiagnosisImage = Column(LargeBinary, nullable=True)
    DiagnosisDescription = Column(String(255), nullable=True)
    ImageMetaData = Column(JSON, nullable=True)
    Geolocation = Column(String(255), nullable=True)
    DeviceTypeId = Column(Integer, ForeignKey("DeviceType.id"), nullable=True)
    DiagnosisResult = Column(String(255), nullable=True)
    RecommendedAction = Column(String(255), nullable=True)
    ConfidenceScore = Column(DECIMAL(5, 2), nullable=True)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime, onupdate=func.now())
    CreatedById = Column(Integer, ForeignKey("User.id"), nullable=True)
    ModifiedById = Column(Integer, ForeignKey("User.id"), nullable=True)


class LivestockData(Base):
    __tablename__ = "LivestockData"

    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("FarmerRegistration.id"), nullable=False)
    LivestockTypeId = Column(Integer, ForeignKey("LivestockType.id"), nullable=True)
    FlockSize = Column(Integer, nullable=True)
    BreedInformation = Column(String(255), nullable=True)
    ProductionPurposeId = Column(Integer, ForeignKey("ProductionPurpose.id"), nullable=True)
    AverageOutputMonthly = Column(DECIMAL(10, 2), nullable=True)
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime, onupdate=func.now())
    CreatedById = Column(Integer, ForeignKey("User.id"), nullable=True)
    ModifiedById = Column(Integer, ForeignKey("User.id"), nullable=True)

# ---------------- SEASONS ----------------
class Season(Base):
    __tablename__ = "seasons"
    id = Column(Integer, primary_key=True, autoincrement=True)
    sub_county_id = Column(Integer)
    season_name = Column(String(100), nullable=False)
    start_month = Column(SmallInteger, nullable=False)
    end_month = Column(SmallInteger, nullable=False)
    notes = Column(Text)


# ---------------- SUB COUNTY ----------------
class SubCounty(Base):
    __tablename__ = "subcountytbl"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    county_id = Column(Integer, ForeignKey("countytbl.id"), nullable=False)


# ---------------- SUSTAINABILITY ----------------
class Sustainability(Base):
    __tablename__ = "sustainability"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    ClimateChallengesId = Column(Integer)
    OtherClimateChallenges = Column(String(255))
    AdaptationStrategiesId = Column(Integer)
    OtherAdaptationChallenges = Column(String(255))
    RenewableEnergyUsedId = Column(Integer)
    OtherRenewableEnergy = Column(String(255))
    EnvironmentalPracticesId = Column(Integer)
    OtherEnvironmentalPractices = Column(String(255))
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer)
    ModifiedById = Column(Integer)


# ---------------- SYSTEM CODE DETAILS ----------------
class SystemCodeDetail(Base):
    __tablename__ = "systemcodedetails"
    id = Column(Integer, primary_key=True, autoincrement=True)
    code_type = Column(String(100), nullable=False)
    code_value = Column(String(100), nullable=False)
    description = Column(Text)


# ---------------- TECHNOLOGY ACCESS ----------------
class TechnologyAccess(Base):
    __tablename__ = "technologyaccess"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    PhoneOwnershipId = Column(Integer)
    InternetAccess = Column(Boolean)
    UseMobileMoney = Column(Boolean)
    AccessToExtensionServicesId = Column(Integer)
    MarketingChannelsUsedId = Column(Integer)
    ChallengesFacedId = Column(Integer)
    OtherChallenges = Column(String(255))
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer)
    ModifiedById = Column(Integer)


# ---------------- TRAINING NEEDS ----------------
class TrainingNeed(Base):
    __tablename__ = "trainingneeds"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    CapacityBuildingInterestId = Column(Integer)
    PreviousTrainingsAttended = Column(String(255))
    PreferredLanguageId = Column(Integer)
    OtherLanguage = Column(String(100))
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime)
    CreatedById = Column(Integer)
    ModifiedById = Column(Integer)


# ---------------- USERS ----------------
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(Enum("Admin","FieldOfficer","Farmer"), server_default="Farmer")
    created_at = Column(DateTime, server_default=func.now())


# ---------------- VILLAGE TABLE ----------------
class Village(Base):
    __tablename__ = "villagetbl"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    sub_county_id = Column(Integer, ForeignKey("subcountytbl.id"), nullable=False)

class FinancialEntry(Base):
    __tablename__ = "financialentries"
    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    EntryType = Column(Enum("Income", "Expense"), nullable=False)
    Category = Column(String(150), nullable=False)
    Amount = Column(DECIMAL(12,2), nullable=False)
    EntryDate = Column(Date, nullable=False)
    Notes = Column(String(255))
    CreatedOn = Column(DateTime, server_default=func.now())
    ModifiedOn = Column(DateTime, server_default=func.now(), onupdate=func.now())
    CreatedById = Column(Integer, ForeignKey("farmerregistration.id"))
    ModifiedById = Column(Integer, ForeignKey("farmerregistration.id"))

class ChatHistory(Base):
    __tablename__ = "chathistory"

    id = Column(Integer, primary_key=True, autoincrement=True)
    FarmerRegistrationId = Column(Integer, ForeignKey("farmerregistration.id"), nullable=False)
    topic = Column(String(150), nullable=True)  # e.g., "Fertilizer Advice", "Weather"
    message = Column(Text, nullable=False)
    sender = Column(Enum("Farmer", "Bot", name="sender_enum"), nullable=False)
    message_type = Column(Enum("Text", "Image", "Audio", name="message_type_enum"), nullable=False, default="Text")
    created_at = Column(DateTime, nullable=True, server_default=func.now())
    synced = Column(Boolean, default=False)
    metadata_info = Column("metadata", Text, nullable=True)
