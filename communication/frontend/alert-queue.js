const STORAGE_KEY = "safeher_pending_alerts";

// Get saved emergency alerts
export function getSavedAlerts() {
  try {
    return JSON.parse(localStorage.getItem(STORAGE_KEY) || "[]");
  } catch (error) {
    console.error("Could not read saved alerts:", error);
    return [];
  }
}

// Save an emergency alert without creating duplicates
export function saveAlert(alert) {
  const alerts = getSavedAlerts();

  const alreadyExists = alerts.some((item) => item.id === alert.id);

  if (alreadyExists) {
    console.log("Alert already exists:", alert.id);
    return;
  }

  alerts.push({
    ...alert,
    status: "QUEUED",
    savedAt: new Date().toISOString(),
  });

  localStorage.setItem(STORAGE_KEY, JSON.stringify(alerts));

  console.log("Emergency alert saved:", alert.id);
}

// Remove an alert after backend submission
export function removeAlert(alertId) {
  const alerts = getSavedAlerts();

  const updatedAlerts = alerts.filter((alert) => alert.id !== alertId);

  localStorage.setItem(STORAGE_KEY, JSON.stringify(updatedAlerts));
}
