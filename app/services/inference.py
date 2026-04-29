from app.models.risk_model import RiskModel
from app.models.time_model import TimeModel

risk_model = RiskModel()
time_model = TimeModel()

def run_inference(data):
    risk = risk_model.predict(data["clinical_features"])
    time = time_model.predict(data["time_features"])

    urgency = "critical" if risk > 0.8 else "moderate"

    return {
        "risk_score": risk,
        "urgency": urgency,
        "estimated_time": time
    }