def prepare_sms_message(alert):
    """
    Prepare an emergency SMS message.
    This function does not send the SMS.
    """

    alert_id = alert.get("id", "Unknown")
    message = alert.get(
        "message",
        "Emergency! Please check on me."
    )

    latitude = alert.get("latitude")
    longitude = alert.get("longitude")
    location_timestamp = alert.get("location_timestamp")

    if latitude is not None and longitude is not None:
        location = (
            f"Last-known location: "
            f"https://maps.google.com/?q={latitude},{longitude}"
        )
    else:
        location = "Location unavailable"

    if location_timestamp:
        location += f"\nLocation time: {location_timestamp}"

    sms_message = (
        "SAFEHER EMERGENCY ALERT\n"
        f"Alert ID: {alert_id}\n"
        f"Message: {message}\n"
        f"{location}\n"
        "\nPlease contact the sender."
    )

    return {
        "success": True,
        "status": "PREPARED",
        "delivery_status": "NOT_SENT",
        "sms_message": sms_message,
        "message": "SMS prepared. User confirmation is required."
    }