# services/carbontracker_service.py

from datetime import date
from sqlalchemy.orm import Session
from models import AgriculturalActivity, CarbonFootprint
from dtos.carbontracker_dtos import (
    DashboardMetricsDTO, PastActivityDTO, AddActivityDTO, AddActivityResponseDTO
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

        total_sequestration = sum(
            f.CarbonAmount if f.EmissionType == "Sequestration" else 0
            for f in footprints
        )
        total_emission = sum(
            f.CarbonAmount if f.EmissionType == "Emission" else 0
            for f in footprints
        )
        net_carbon_saved = total_sequestration - total_emission

        # Month-over-month reduction rate
        month_carbon = {}
        for f in footprints:
            month_key = f.ActivityDate.strftime("%Y-%m")
            month_carbon[month_key] = month_carbon.get(month_key, 0)
            month_carbon[month_key] += f.CarbonAmount if f.EmissionType == "Sequestration" else -f.CarbonAmount

        sorted_months = sorted(month_carbon.keys())
        if len(sorted_months) >= 2:
            last_val = month_carbon[sorted_months[-2]]
            this_val = month_carbon[sorted_months[-1]]
            reduction_rate = ((this_val - last_val) / abs(last_val)) * 100 if last_val != 0 else 0
        else:
            reduction_rate = 0

        eco_score = min(max(int(net_carbon_saved), 0), 100)

        return DashboardMetricsDTO(
            carbon_saved=net_carbon_saved,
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
