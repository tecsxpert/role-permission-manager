from flask import Flask, request, jsonify
from services.groq_client import GroqClient

app = Flask(__name__)
client = GroqClient()


@app.route("/describe", methods=["POST"])
def describe():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    # Validation
    if not role or not isinstance(role, str):
        return jsonify({"error": "Valid role is required"}), 400

    # Improved prompt
    prompt = f"""
    You are an expert in Role-Based Access Control (RBAC).

    Describe the role: {role}

    Include:
    - Key responsibilities
    - Typical use cases
    - Importance in system security

    Keep it clear and professional.
    """

    response = client.generate(prompt)

    # Failure handling
    if not response:
        return jsonify({"error": "AI service failed"}), 500

    return jsonify({"description": response})


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    # Validation
    if not role or not isinstance(role, str):
        return jsonify({"error": "Valid role is required"}), 400

    # Improved prompt
    prompt = f"""
    You are an expert in Role-Based Access Control (RBAC).

    Suggest permissions for the role: {role}

    Return:
    - A clear list of permissions
    - Short explanation for each

    Keep it structured and concise.
    """

    response = client.generate(prompt)

    # Failure handling
    if not response:
        return jsonify({"error": "AI service failed"}), 500

    return jsonify({"permissions": response})


if __name__ == "__main__":
    app.run(debug=True)