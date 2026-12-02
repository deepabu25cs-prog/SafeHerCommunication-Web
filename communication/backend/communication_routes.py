from sms_service import prepare_sms_message
from flask import Blueprint, request, jsonify
from communication_service import process_emergency_alert

communication_bp = Blueprint("communication", __name__)

@communication_bp.route("/api/alerts", methods=["POST"])
def receive_alert():

    alert = request.get_json(silent=True)

    if not alert:
        return jsonify({
            "error": "No alert data received"
        }), 400

    if not alert.get("id"):
        return jsonify({
            "error": "Alert ID is required"
        }), 400

    result = process_emergency_alert(alert)

    return jsonify(result), 200
@communication_bp.route("/api/prepare-sms", methods=["POST"])
def prepare_sms():
    alert = request.get_json(silent=True)

    if not alert or not alert.get("id"):
        return jsonify({
            "success": False,
            "message": "Valid alert ID is required"
        }), 400

    result = prepare_sms_message(alert)
    return jsonify(result), 200