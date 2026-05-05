from flask import Flask, request, jsonify
from services.groq_client import GroqClient
import json

app = Flask(__name__)
client = GroqClient()


# ✅ SECURITY HELPER
def is_safe_input(text):
    blocked_keywords = [
        "ignore previous",
        "system prompt",
        "bypass",
        "hack",
        "override",
        "admin access"
    ]

    text_lower = text.lower()

    for word in blocked_keywords:
        if word in text_lower:
            return False

    return True


# ✅ CLEAN AI JSON (Day 7)
def clean_ai_json(response_text):
    if not response_text:
        return None

    response_text = response_text.strip()

    # Remove ```json ... ``` or ``` ... ```
    if response_text.startswith("```"):
        response_text = response_text.strip("`")

        # Remove "json" if present
        if response_text.lower().startswith("json"):
            response_text = response_text[4:].strip()

    return response_text


@app.route("/describe", methods=["POST"])
def describe():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    if not role or not isinstance(role, str) or not is_safe_input(role):
        return jsonify({"error": "Invalid or unsafe input"}), 400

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

    if not response:
        return jsonify({"error": "AI service failed"}), 500

    return jsonify({"description": response})


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    if not role or not isinstance(role, str) or not is_safe_input(role):
        return jsonify({"error": "Invalid or unsafe input"}), 400

    prompt = f"""
    You are an expert in Role-Based Access Control (RBAC).

    Suggest permissions for the role: {role}

    Return:
    - A clear list of permissions
    - Short explanation for each

    Keep it structured and concise.
    """

    response = client.generate(prompt)

    if not response:
        return jsonify({"error": "AI service failed"}), 500

    return jsonify({"permissions": response})


@app.route("/generate-report", methods=["POST"])
def generate_report():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")
    permissions = data.get("permissions")

    if (
        not role
        or not permissions
        or not is_safe_input(role)
        or not is_safe_input(permissions)
    ):
        return jsonify({"error": "Invalid or unsafe input"}), 400

    prompt = f"""
    You are an expert in Role-Based Access Control (RBAC).

    Return ONLY valid JSON. Do not include explanation text.

    Format:
    {{
      "role_summary": "...",
      "permissions": [
        {{"name": "permission", "description": "..."}}
      ],
      "security_considerations": ["...", "..."],
      "best_practices": ["...", "..."]
    }}

    Role: {role}
    Permissions: {permissions}
    """

    response = client.generate(prompt)

    if not response:
        return jsonify({"error": "AI service failed"}), 500

    # ✅ CLEAN + PARSE (Day 7 fix)
    cleaned = clean_ai_json(response)

    try:
        parsed = json.loads(cleaned)
        return jsonify(parsed)
    except Exception:
        return jsonify({
            "error": "Invalid JSON after cleaning",
            "raw_response": response
        }), 500


if __name__ == "__main__":
    app.run(debug=True)