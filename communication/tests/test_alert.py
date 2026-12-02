import json
from urllib.request import Request, urlopen

alert = {
    "id": "demo-003",
    "message": "This is a test alert",
    "location": "Demo location"
}

data = json.dumps(alert).encode("utf-8")

request = Request(
    "http://127.0.0.1:5000/api/alerts",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urlopen(request) as response:
        print("Response:", response.status)
        print(response.read().decode("utf-8"))
except Exception as error:
    print("Test failed:", error)