from fastapi import APIRouter

from backend.services.incident_store import get_all_incidents

router = APIRouter()


@router.get("/summary")
def get_analytics():

    incidents = get_all_incidents()

    total = len(incidents)

    high = sum(1 for item in incidents if item["risk_level"] == "High")
    medium = sum(1 for item in incidents if item["risk_level"] == "Medium")
    low = sum(1 for item in incidents if item["risk_level"] == "Low")

    return {
        "total_incidents": total,
        "high_risk": high,
        "medium_risk": medium,
        "low_risk": low,
        "status": "Analytics updated successfully"
    }


@router.get("/history")
def get_threat_history():

    return {
        "incidents": get_all_incidents()
    }