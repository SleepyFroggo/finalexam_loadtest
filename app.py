from flask import Flask, request, jsonify

# Initialize Flask application
application = Flask(__name__)

# Sample login accounts used for testing
test_accounts = {
    "alphaUser": "alpha123",
    "betaUser": "beta123",
    "gammaUser": "gamma123",
    "deltaUser": "delta123",
    "epsilonUser": "epsilon123",
    "zetaUser": "zeta123",
    "etaUser": "eta123",
    "thetaUser": "theta123",
    "iotaUser": "iota123",
    "kappaUser": "kappa123",
    "lambdaUser": "lambda123",
    "muUser": "mu123",
    "nuUser": "nu123",
    "xiUser": "xi123",
    "omicronUser": "omicron123"
}

# Endpoint for login authentication
@application.route("/login", methods=["POST"])
def authenticate_user():
    payload = request.get_json()

    input_username = payload.get("username")
    input_password = payload.get("password")

    # Validate credentials
    if input_username in test_accounts and test_accounts[input_username] == input_password:
        return jsonify({
            "message": "Login successful",
            "username": input_username
        }), 200

    return jsonify({
        "message": "Authentication failed"
    }), 401


# Start the server
if __name__ == "__main__":
    application.run(host="0.0.0.0", port=5000)