from datetime import datetime

incidents = []


def save_incident(data):
    data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    incidents.append(data)


def get_all_incidents():
    return incidents