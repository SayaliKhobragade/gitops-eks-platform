
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)


# Home endpoint
@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to My GitOps EKS Platform!",
        "application_status": "Healthy",
        "environment": "Development",
        "version": "1.0.0"
    })


# Health check endpoint
@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy"
    }), 200


# Version endpoint
@app.route("/version")
def version():
    return jsonify({
        "application": "GitOps EKS Platform",
        "version": "1.0.0"
    })


# Start the application
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
