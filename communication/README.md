SafeHer AI – Network-Aware Emergency Communication Module

1. Project Overview

This project is the Network-Aware Emergency Communication Module of SafeHer AI.

Its purpose is to manage emergency alert communication when internet connectivity is available, unavailable, or restored.

The module demonstrates the proposed Reliability-Aware Adaptive Communication Protocol (RAACP).

RAACP coordinates:

- Internet-based alert submission.
- Local storage of pending alerts.
- Retry after network restoration.
- Duplicate alert prevention.
- SMS message preparation.
- Communication status reporting.

2. Technologies Used

- Frontend: HTML, CSS, JavaScript
- Backend: Python and Flask
- Database: SQLite
- Network monitoring: Browser Network API
- Testing: Python test scripts

3. Project Structure

communication/
├── frontend/
│ ├── network-monitor.js
│ ├── alert-queue.js
│ ├── communication.js
│ ├── retry-manager.js
│ └── communication.css
├── backend/
│ ├── app.py
│ ├── communication_routes.py
│ ├── communication_service.py
│ └── sms_service.py
├── tests/
│ ├── test_alert.py
│ ├── test_frontend.html
│ ├── test_sms.py
│ └── test_sms_api.py
└── README.md

4. Main Features

Internet Communication

Emergency alerts are submitted to the Flask backend when internet connectivity is available.

Offline Alert Queue

When submission is unavailable, alerts are stored locally in the browser for later retry.

Automatic Retry

Pending alerts are retried when the browser detects that the network is back online or when the test page is opened.

Duplicate Prevention

The backend uses SQLite to identify previously processed alert IDs and prevent duplicate processing.

SMS Fallback Preparation

The backend prepares an emergency SMS containing the alert information and available last-known location.

The current prototype does not send SMS automatically.

Communication Status

The module distinguishes between queued alerts, backend submission, and SMS preparation.

5. How to Run the Backend

Open a terminal in VS Code.

Navigate to the backend folder:

cd communication/backend

Start the Flask server:

python app.py

Keep this terminal open while testing.

6. How to Test

Open another VS Code terminal.

Navigate to the communication folder:

cd communication

Run the alert test:

python tests/test_alert.py

Run the SMS preparation test:

python tests/test_sms.py

Run the SMS API test:

python tests/test_sms_api.py

The SMS API test should return HTTP status 200 when the backend endpoint works correctly.

For the frontend test, start VS Code Live Server using "tests/test_frontend.html".

7. API Endpoints

Method| Endpoint| Purpose
POST| "/api/alerts"| Submit an emergency alert
POST| "/api/prepare-sms"| Prepare an emergency SMS message

8. RAACP Communication Logic

1. Receive an emergency alert.
1. Check internet connectivity.
1. If internet is available, attempt backend submission.
1. If submission fails or internet is unavailable, save the alert locally.
1. Retry pending alerts when the browser detects network restoration.
1. Prevent duplicate processing using the alert ID.
1. Prepare an SMS message when the SMS preparation endpoint is requested.

1. Testing Performed

The following checks have been performed during development:

- Online alert submission.
- Offline alert queueing.
- Retry after network restoration.
- Duplicate alert detection.
- Backend submission status.
- SMS message preparation.
- SMS API response with HTTP 200.

These are prototype test observations, not proof of guaranteed emergency delivery.

10. Current Limitations

- SMS messages are prepared but are not automatically sent.
- Real SMS delivery requires an authorized SMS gateway or supported device integration.
- FCM trusted-contact notifications are not implemented in this prototype.
- Browser local storage is used for the offline queue; it is not encrypted durable emergency storage.
- Retry depends on the browser page being open.
- Browser network status does not guarantee backend reachability.
- HTTP 200 or backend submission does not prove that a recipient received or acknowledged an alert.

11. Future Improvements

- Integrate an authorized SMS gateway.
- Integrate Firebase Cloud Messaging.
- Use more durable and secure local storage.
- Add authenticated backend communication.
- Add recipient acknowledgment tracking.
- Conduct physical-device and network-condition testing.

12. Project Scope

This repository contains only the network-aware emergency communication module of SafeHer AI. It is designed to be integrated with the other application modules developed by the team.

Note: This is an academic prototype and does not guarantee emergency alert delivery.
