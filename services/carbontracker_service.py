# services/carbontracker_service.py

from datetime import date
from sqlalchemy.orm import Session
from models import AgriculturalActivity, CarbonFootprint
from dtos.carbontracker_dtos import (
    DashboardMetricsDTO, PastActivityDTO, AddActivityDTO, AddActivityResponseDTO, SyncCarbonFootprintDTO
)

class CarbonTrackerService:
    def __init__(self, db_session: Session):
        self.db = db_session

    # ---------------- DASHBOARD METRICS ----------------
    def get_dashboard_metrics(self, farmer_id: int) -> DashboardMetricsDTO:
        footprints = (
            self.db.query(CarbonFootprint)
            .filter(CarbonFootprint.FarmerRegistrationId == farmer_id)
            .order_by(CarbonFootprint.ActivityDate.asc())
            .all()
        )

        if not footprints:
            return DashboardMetricsDTO(carbon_saved=0, reduction_rate=0, eco_score=0)

        # ---------------- Month-wise emissions (ignore sequestration for emissions trend) ----------------
        month_emissions = {}
        for f in footprints:
            month_key = f.ActivityDate.strftime("%Y-%m")
            if month_key not in month_emissions:
                month_emissions[month_key] = 0

            if f.EmissionType == "Emission":
                month_emissions[month_key] += f.CarbonAmount
            elif f.EmissionType == "Sequestration":
                # sequestration reduces the month's net emissions
                month_emissions[month_key] -= f.CarbonAmount

        sorted_months = sorted(month_emissions.keys())

        carbon_saved = 0
        reduction_rate = 0
        eco_score = 0

        if len(sorted_months) >= 2:
            last_month = sorted_months[-2]
            this_month = sorted_months[-1]

            last_val = month_emissions[last_month]
            this_val = month_emissions[this_month]

            # Carbon Saved = last month – this month
            carbon_saved = last_val - this_val

            # Reduction Rate = (saved ÷ last month) × 100
            if last_val > 0:
                reduction_rate = (carbon_saved / last_val) * 100
            else:
                reduction_rate = 0

            # Eco Score = +10 points per 10% reduction, capped at 100
            eco_score = min(int(reduction_rate), 100) if reduction_rate > 0 else 0

        return DashboardMetricsDTO(
            carbon_saved=round(carbon_saved, 2),
            reduction_rate=round(reduction_rate, 2),
            eco_score=eco_score
        )

    # ---------------- PAST ACTIVITIES ----------------
    def get_past_activities(self, farmer_id: int) -> list[PastActivityDTO]:
        footprints = (
            self.db.query(CarbonFootprint, AgriculturalActivity)
            .join(AgriculturalActivity, CarbonFootprint.ActivityId == AgriculturalActivity.id)
            .filter(CarbonFootprint.FarmerRegistrationId == farmer_id)
            .order_by(CarbonFootprint.ActivityDate.asc())
            .all()
        )

        activity_list = []
        prev_carbon = None

        for cf, activity in footprints:
            carbon = cf.CarbonAmount if cf.EmissionType == "Emission" else -cf.CarbonAmount
            if prev_carbon is None:
                deficit = 0
                dot_color = "green"
            else:
                deficit_val = carbon - prev_carbon
                deficit = deficit_val
                dot_color = "green" if deficit_val < 0 else "red"

            activity_list.append(PastActivityDTO(
                activity_name=activity.ActivityName,
                activity_date=cf.ActivityDate.strftime("%Y-%m-%d"),
                carbon_amount=carbon,
                deficit=deficit,
                dot_color=dot_color
            ))
            prev_carbon = carbon

        return activity_list

    # ---------------- ADD ACTIVITY ----------------
    def add_activity(self, farmer_id: int, data: AddActivityDTO) -> AddActivityResponseDTO:
        if data.activity_date > date.today():
            raise ValueError("Activity date cannot be in the future.")

        activity = self.db.query(AgriculturalActivity).filter_by(id=data.activity_id).first()
        if not activity:
            raise ValueError("Selected activity does not exist.")

        carbon_amount = activity.AvgCarbonEmissions

        new_cf = CarbonFootprint(
            FarmerRegistrationId=farmer_id,
            ActivityId=data.activity_id,
            EmissionType="Emission",
            CarbonAmount=carbon_amount,
            ActivityDate=data.activity_date,
            Notes=data.notes,
            CreatedById=farmer_id
        )

        self.db.add(new_cf)
        self.db.commit()
        self.db.refresh(new_cf)

        return AddActivityResponseDTO(
            id=new_cf.id,
            activity_name=activity.ActivityName,
            carbon_amount=carbon_amount,
            activity_date=data.activity_date.strftime("%Y-%m-%d")
        )

    # ---------------- CALCULATE CARBON IMPACT ----------------
    def calculate_carbon_impact(self, activity_id: int) -> float:
        activity = self.db.query(AgriculturalActivity).filter_by(id=activity_id).first()
        if not activity:
            raise ValueError("Selected activity does not exist.")
        return activity.AvgCarbonEmissions

    def sync_activities(self, farmer_id: int, data: list[SyncCarbonFootprintDTO]):
        new_records = []
        for item in data:
            new_cf = CarbonFootprint(
                FarmerRegistrationId=farmer_id,
                ActivityId=item.activity_id,
                EmissionType=item.emission_type,
                CarbonAmount=item.carbon_amount,
                ActivityDate=item.activity_date,
                Notes=item.notes,
                CreatedById=farmer_id
            )
            self.db.add(new_cf)
            new_records.append(new_cf)
        self.db.commit()
        return {"synced": len(new_records)}

