import json
from urllib.request import Request, urlopen

alert = {
    "id": "SMS-TEST-002",
    "message": "Emergency assistance requested",
    "latitude": 12.9716,
    "longitude": 77.5946,
    "location_timestamp": "2026-12-01T10:00:00Z"
}

data = json.dumps(alert).encode("utf-8")

request = Request(
    "http://127.0.0.1:5000/api/prepare-sms",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urlopen(request) as response:
        print("HTTP Status:", response.status)
        print(response.read().decode("utf-8"))
except Exception as error:
    print("Test failed:", error)