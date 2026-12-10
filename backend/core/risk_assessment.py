
def assess_risk(risk_score):

    if risk_score >= 70:
        risk_level = "High"
        priority = "Critical"
        action = "Immediate security investigation required."

    elif risk_score >= 30:
        risk_level = "Medium"
        priority = "Moderate"
        action = "Further security monitoring required."

    else:
        risk_level = "Low"
        priority = "Low"
        action = "Continue regular security monitoring."

    return {
        "risk_score": risk_score,
        "risk_level": risk_level,
        "priority": priority,
        "recommended_action": action
    }
