import sqlite3
from datetime import datetime, timezone

DATABASE = "safeher_alerts.db"


# Create database table if it does not exist
def initialize_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS processed_alerts (
    alert_id TEXT PRIMARY KEY,
    message TEXT,
    location TEXT,
    received_at TEXT,
    delivery_status TEXT DEFAULT 'SUBMITTED'
)
    """)
    cursor = connection.cursor()

    cursor.execute("PRAGMA table_info(processed_alerts)")
    columns = [row[1] for row in cursor.fetchall()]

    if "delivery_status" not in columns:
        cursor.execute("""
            ALTER TABLE processed_alerts
            ADD COLUMN delivery_status TEXT DEFAULT 'SUBMITTED'
        """)

    connection.commit()

    connection.commit()
    connection.close()


# Process an emergency alert
def process_emergency_alert(alert):

    alert_id = alert.get("id")

    if not alert_id:
        return {
            "success": False,
            "message": "Alert ID is required"
        }

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    # Check whether this alert was already processed
    cursor.execute(
        "SELECT alert_id FROM processed_alerts WHERE alert_id = ?",
        (alert_id,)
    )

    existing_alert = cursor.fetchone()

    if existing_alert:
        connection.close()

        return {
    "success": True,
    "duplicate": True,
    "alert_id": alert_id,
    "status": "SUBMITTED",
    "message": "Alert was already processed"
}

    location = alert.get("location", "Location unavailable")
    message = alert.get("message", "Emergency alert received")

    received_at = datetime.now(timezone.utc).isoformat()

    # Save the new alert
    cursor.execute("""
    INSERT INTO processed_alerts
    (alert_id, message, location, received_at, delivery_status)
    VALUES (?, ?, ?, ?, ?)
""", (
    alert_id,
    message,
    location,
    received_at,
    "SUBMITTED"
))

    connection.commit()
    connection.close()

    print("New emergency alert received:", alert_id)

    return {
    "success": True,
    "duplicate": False,
    "alert_id": alert_id,
    "status": "SUBMITTED",
    "message": "Alert accepted by backend",
    "received_at": received_at
}


initialize_database()