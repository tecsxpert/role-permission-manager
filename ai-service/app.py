from flask import Flask, request, jsonify
from services.groq_client import GroqClient
import json
import re

# ✅ Rate Limiter
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

app = Flask(__name__)
client = GroqClient()

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["30 per minute"]
)


# ---------------------------
# SECURITY (Day 3)
# ---------------------------
def sanitize_input(text):
    if not text or not isinstance(text, str):
        return None

    # ✅ Remove HTML tags
    text = re.sub(r"<.*?>", "", text)

    # ✅ Detect prompt injection
    blocked_keywords = [
        "ignore previous",
        "system prompt",
        "bypass",
        "hack",
        "override",
        "act as",
        "admin access"
    ]

    lower_text = text.lower()

    for word in blocked_keywords:
        if word in lower_text:
            return None

    return text.strip()


# ---------------------------
# CLEAN AI JSON (Day 7)
# ---------------------------
def clean_ai_json(response_text):
    if not response_text:
        return None

    response_text = response_text.strip()

    if response_text.startswith("```"):
        response_text = response_text.strip("`")

        if response_text.lower().startswith("json"):
            response_text = response_text[4:].strip()

    return response_text


# ---------------------------
# STANDARD RESPONSE FORMAT (Day 8)
# ---------------------------
def success_response(data):
    return jsonify({
        "success": True,
        "data": data
    })


def error_response(message, code=400):
    return jsonify({
        "success": False,
        "error": message
    }), code


# ---------------------------
# ENDPOINTS
# ---------------------------

@app.route("/describe", methods=["POST"])
def describe():
    data = request.json

    if not data:
        return error_response("Request body required")

    role = sanitize_input(data.get("role"))

    if not role:
        return error_response("Invalid or unsafe input")

    prompt = f"""
    You are an expert in RBAC.

    Describe the role: {role}
    """

    response = client.generate(prompt)

    if not response:
        return error_response("AI service failed", 500)

    return success_response({
        "description": response
    })


@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.json

    if not data:
        return error_response("Request body required")

    role = sanitize_input(data.get("role"))

    if not role:
        return error_response("Invalid or unsafe input")

    prompt = f"""
    Suggest permissions for role: {role}
    """

    response = client.generate(prompt)

    if not response:
        return error_response("AI service failed", 500)

    return success_response({
        "permissions": response
    })


@app.route("/generate-report", methods=["POST"])
def generate_report():
    data = request.json

    if not data:
        return error_response("Request body required")

    role = sanitize_input(data.get("role"))
    permissions = sanitize_input(data.get("permissions"))

    if not role or not permissions:
        return error_response("Invalid or unsafe input")

    prompt = f"""
    Return ONLY valid JSON.

    {{
      "role_summary": "...",
      "permissions": [
        {{"name": "...", "description": "..."}}
      ],
      "security_considerations": ["..."],
      "best_practices": ["..."]
    }}

    Role: {role}
    Permissions: {permissions}
    """

    response = client.generate(prompt)

    if not response:
        return error_response("AI service failed", 500)

    cleaned = clean_ai_json(response)

    try:
        parsed = json.loads(cleaned)
        return success_response(parsed)
    except Exception:
        return jsonify({
            "success": False,
            "error": "Invalid JSON after cleaning",
            "raw_response": response
        }), 500


if __name__ == "__main__":
    app.run(debug=True)