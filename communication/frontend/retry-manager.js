import { getSavedAlerts, removeAlert } from "./alert-queue.js";

let isRetrying = false;

// Retry saved emergency alerts
export async function retrySavedAlerts() {
  if (!navigator.onLine || isRetrying) {
    return;
  }

  isRetrying = true;

  try {
    const alerts = getSavedAlerts();

    for (const alert of alerts) {
      try {
        const response = await fetch("http://127.0.0.1:5000/api/alerts", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(alert),
        });

        if (!response.ok) {
          console.log("Retry failed:", alert.id);
          continue;
        }

        const result = await response.json();

        if (result.success === true) {
          removeAlert(alert.id);

          console.log("Alert accepted by backend:", alert.id);
        } else {
          console.log("Backend did not accept alert:", alert.id);
        }
      } catch (error) {
        console.log("Connection failed. Alert remains queued:", alert.id);

        break;
      }
    }
  } finally {
    isRetrying = false;
  }
}

// Retry when internet returns
window.addEventListener("online", () => {
  console.log("Network restored. Retrying pending alerts...");
  retrySavedAlerts();
});
