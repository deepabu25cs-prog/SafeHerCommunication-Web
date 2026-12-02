// Check whether the device has an internet connection

export function checkInternet() {
  return navigator.onLine;
}

// Listen for internet connection changes

export function monitorNetwork(callback) {
  window.addEventListener("online", () => {
    callback(true);
  });

  window.addEventListener("offline", () => {
    callback(false);
  });
}
