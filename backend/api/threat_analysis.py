
from fastapi import APIRouter
from pydantic import BaseModel

from backend.services.threat_intelligence import get_threat_intelligence
from backend.services.incident_response import generate_incident_response
from backend.services.incident_store import save_incident
from backend.services.gemini_service import analyze_with_gemini
from backend.core.risk_assessment import assess_risk

router = APIRouter()


class ThreatRequest(BaseModel):
    description: str


@router.post("/analyze")
def analyze_threat(request: ThreatRequest):

    text = request.description.lower()

    keywords = {
        "phishing": 30,
        "malware": 40,
        "ransomware": 50,
        "suspicious": 20,
        "unauthorized": 30,
        "data breach": 50
    }

    score = 0
    detected_threats = []

    for keyword, points in keywords.items():
        if keyword in text:
            score += points
            detected_threats.append(keyword)

    score = min(score, 100)

    # Threat Intelligence
    threat_details = get_threat_intelligence(detected_threats)

    # Risk Assessment
    risk_details = assess_risk(score)

    # Incident Response
    incident_details = generate_incident_response(
        detected_threats,
        risk_details["risk_level"]
    )

    # Gemini AI Analysis
    gemini_analysis = analyze_with_gemini(request.description)

    result = {
        "threat": request.description,
        "risk_score": score,
        "risk_level": risk_details["risk_level"],
        "priority": risk_details["priority"],
        "recommended_action": risk_details["recommended_action"],
        "detected_indicators": detected_threats,
        "threat_intelligence": threat_details,
        "incident_response": incident_details,
        "gemini_analysis": gemini_analysis,
        "status": "Analysis completed"
    }

    # Save Incident
    save_incident(result)

    return result
