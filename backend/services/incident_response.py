
def generate_incident_response(threats, risk_level):

    if risk_level == "High":
        priority = "Emergency"
        actions = [
            "Isolate affected systems",
            "Block suspicious network activity",
            "Investigate security logs",
            "Protect sensitive data",
            "Restore systems from safe backups"
        ]

    elif risk_level == "Medium":
        priority = "Warning"
        actions = [
            "Investigate suspicious activity",
            "Monitor network traffic",
            "Review security logs",
            "Strengthen access controls"
        ]

    else:
        priority = "Normal"
        actions = [
            "Continue security monitoring",
            "Review system activity",
            "Maintain regular security updates"
        ]

    return {
        "incident_priority": priority,
        "detected_threats": threats,
        "response_actions": actions,
        "response_status": "Response plan generated"
    }
