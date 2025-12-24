# Import Flask to create a web application
# Import jsonify to return JSON responses
from flask import Flask, jsonify

# Import requests to make HTTP calls to other services
import requests

# Create a Flask application instance
app = Flask(__name__)


# SERVICES TO MONITOR
# This dictionary contains the 3 endpoints
# Key   = service name
# Value = service URL
SERVICES = {
    "service_A": "https://example.com",
    "service_B": "https://httpstat.us/200",
    "service_C": "https://httpstat.us/503"
}

# FUNCTION TO CHECK SERVICE HEALTH


def check_service(url):
    """
    Sends an HTTP GET request to a service URL.
    Returns 'UP' if the service responds with HTTP 200.
    Returns 'DOWN' if the service fails or times out.
    """
    try:
        # Send request with a timeout of 2 seconds
        response = requests.get(url, timeout=2)

        # If response status code is 200, service is healthy
        if response.status_code == 200:
            return "UP"
        else:
            return "DOWN"

    # If request fails (timeout, connection error, etc.)
    except requests.RequestException:
        return "DOWN"

# ----------------------------------------
# HEALTH ENDPOINT
# ----------------------------------------


@app.route("/health")
def health():
    """
    This endpoint checks all services and
    returns their health status as JSON.
    """
    health_status = {}

    # Loop through each service and check its status
    for name, url in SERVICES.items():
        health_status[name] = check_service(url)

    # Return the results as a JSON response
    return jsonify(health_status)


# ----------------------------------------
# APPLICATION ENTRY POINT
# ----------------------------------------
if __name__ == "__main__":
    # Start the Flask web server on port 5000
    app.run(port=5000)
