
THREAT_INTELLIGENCE = {
    "phishing": {
        "category": "Social Engineering",
        "severity": "Medium",
        "recommendation": "Verify suspicious emails and links."
    },
    "malware": {
        "category": "Malicious Software",
        "severity": "High",
        "recommendation": "Scan and isolate infected systems."
    },
    "ransomware": {
        "category": "Cyber Extortion",
        "severity": "Critical",
        "recommendation": "Isolate affected devices and restore safe backups."
    },
    "data breach": {
        "category": "Data Security",
        "severity": "Critical",
        "recommendation": "Secure exposed data and investigate access logs."
    }
}


def get_threat_intelligence(indicators):

    results = []

    for indicator in indicators:
        if indicator in THREAT_INTELLIGENCE:
            results.append({
                "indicator": indicator,
                **THREAT_INTELLIGENCE[indicator]
            })

    return results

