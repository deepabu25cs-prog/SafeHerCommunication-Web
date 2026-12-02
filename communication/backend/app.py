from flask import Flask, jsonify
from flask_cors import CORS
from communication_routes import communication_bp

app = Flask(__name__)

# Allow frontend requests
CORS(app)

# Register communication routes
app.register_blueprint(communication_bp)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "SafeHer Communication Backend is running!",
        "status": "active"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5000)