
import sqlite3
import json

DATABASE_NAME = "astraguard.db"


def get_connection():

    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row

    return connection


def create_table():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            threat TEXT,
            risk_score INTEGER,
            risk_level TEXT,
            priority TEXT,
            recommended_action TEXT,
            timestamp TEXT,
            detected_indicators TEXT,
            threat_intelligence TEXT,
            incident_response TEXT
        )
    """)

    # Update existing database if columns are missing
    existing_columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(incidents)"
        ).fetchall()
    ]

    new_columns = {
        "detected_indicators": "TEXT",
        "threat_intelligence": "TEXT",
        "incident_response": "TEXT"
    }

    for column, data_type in new_columns.items():

        if column not in existing_columns:

            connection.execute(
                f"ALTER TABLE incidents ADD COLUMN {column} {data_type}"
            )

    connection.commit()
    connection.close()


def save_to_database(data):

    connection = get_connection()

    connection.execute("""
        INSERT INTO incidents (
            threat,
            risk_score,
            risk_level,
            priority,
            recommended_action,
            timestamp,
            detected_indicators,
            threat_intelligence,
            incident_response
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data["threat"],
        data["risk_score"],
        data["risk_level"],
        data["priority"],
        data["recommended_action"],
        data["timestamp"],
        json.dumps(data.get("detected_indicators", [])),
        json.dumps(data.get("threat_intelligence", [])),
        json.dumps(data.get("incident_response", {}))
    ))

    connection.commit()
    connection.close()


def get_database_incidents():

    connection = get_connection()

    cursor = connection.execute(
        "SELECT * FROM incidents ORDER BY id DESC"
    )

    incidents = [dict(row) for row in cursor.fetchall()]

    for incident in incidents:

        incident["detected_indicators"] = json.loads(
            incident.get("detected_indicators") or "[]"
        )

        incident["threat_intelligence"] = json.loads(
            incident.get("threat_intelligence") or "[]"
        )

        incident["incident_response"] = json.loads(
            incident.get("incident_response") or "{}"
        )

    connection.close()

    return incidents
