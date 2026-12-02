import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "backend")
)

from sms_service import prepare_sms_message

test_alert = {
    "id": "SMS-DEMO-001",
    "message": "Emergency assistance requested",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "location_timestamp": "2026-12-01T10:00:00Z"
}

result = prepare_sms_message(test_alert)

print("SMS TEST RESULT")
print("----------------")
print("Status:", result["status"])
print("Delivery:", result["delivery_status"])
print("Message:")
print(result["sms_message"])