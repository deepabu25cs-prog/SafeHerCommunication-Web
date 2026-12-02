import { checkInternet } from "./network-monitor.js";
import { saveAlert } from "./alert-queue.js";

// RAACP: Select the communication channel
export async function selectCommunicationChannel(alert) {
  // Check whether internet is available
  if (checkInternet()) {
    try {
      const response = await fetch("http://127.0.0.1:5000/api/alerts", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(alert),
      });

      if (!response.ok) {
        throw new Error("Backend submission failed");
      }

      const result = await response.json();

      return {
        channel: "INTERNET",
        status: result.status || "SUBMITTED",
        duplicate: result.duplicate,
        message: result.message,
        alertId: result.alert_id,
      };
    } catch (error) {
      console.error("Internet submission failed:", error);
    }
  }

  // Save alert locally if internet is unavailable
  saveAlert(alert);

  return {
    channel: "LOCAL_STORAGE",
    status: "QUEUED",
    message: "Internet unavailable. Alert saved for retry.",
    alertId: alert.id,
  };
}

// Keep the existing function name for compatibility
export async function sendEmergencyAlert(alert) {
  const result = await selectCommunicationChannel(alert);

  console.log("Communication result:", result);

  return result;
}
