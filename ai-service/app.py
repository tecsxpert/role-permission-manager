from flask import Flask, request, jsonify
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from services.groq_client import GroqClient
from datetime import datetime
import json
import os

app = Flask(__name__)
client = GroqClient()

# ----------------------------
# RATE LIMITER
# ----------------------------
limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["30 per minute"],
    storage_uri="memory://"
)

# ----------------------------
# LOAD PROMPT FROM FILE
# ----------------------------
def load_prompt(filename, **kwargs):
    prompt_path = os.path.join(os.path.dirname(__file__), "prompts", filename)
    with open(prompt_path, "r") as f:
        template = f.read()
    return template.format(**kwargs)


# ----------------------------
# SECURITY HELPER
# ----------------------------
def is_safe_input(text):
    blocked_keywords = [
        "ignore previous",
        "system prompt",
        "bypass",
        "hack",
        "override",
        "admin access",
        "drop table",
        "select *",
        "<script>",
        "javascript:"
    ]
    text_lower = text.lower()
    for word in blocked_keywords:
        if word in text_lower:
            return False
    return True


# ----------------------------
# CLEAN AI JSON
# ----------------------------
def clean_ai_json(response_text):
    if not response_text:
        return None

    response_text = response_text.strip()

    if response_text.startswith("```"):
        lines = response_text.split("\n")
        lines = [l for l in lines if not l.strip().startswith("```")]
        response_text = "\n".join(lines)

    if response_text.lower().startswith("json"):
        response_text = response_text[4:].strip()

    return response_text.strip()


# ----------------------------
# DESCRIBE
# ----------------------------
@app.route("/describe", methods=["POST"])
@limiter.limit("30 per minute")
def describe():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    if not role or not isinstance(role, str) or not is_safe_input(role):
        return jsonify({"error": "Invalid or unsafe input"}), 400

    try:
        prompt = load_prompt("describe_prompt.txt", role=role)
    except FileNotFoundError:
        return jsonify({"error": "Prompt template not found"}), 500

    response = client.generate(prompt)

    if not response:
        return jsonify({
            "error": "AI service unavailable",
            "is_fallback": True
        }), 500

    return jsonify({
        "role": role,
        "description": response,
        "generated_at": datetime.utcnow().isoformat()
    })


# ----------------------------
# RECOMMEND
# ----------------------------
@app.route("/recommend", methods=["POST"])
@limiter.limit("30 per minute")
def recommend():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")

    if not role or not isinstance(role, str) or not is_safe_input(role):
        return jsonify({"error": "Invalid or unsafe input"}), 400

    try:
        prompt = load_prompt("recommend_prompt.txt", role=role)
    except FileNotFoundError:
        return jsonify({"error": "Prompt template not found"}), 500

    response = client.generate(prompt)

    if not response:
        return jsonify({
            "error": "AI service unavailable",
            "is_fallback": True
        }), 500

    cleaned = clean_ai_json(response)
    try:
        recommendations = json.loads(cleaned)
        return jsonify({
            "role": role,
            "recommendations": recommendations,
            "generated_at": datetime.utcnow().isoformat()
        })
    except Exception:
        return jsonify({
            "role": role,
            "recommendations": response,
            "generated_at": datetime.utcnow().isoformat()
        })


# ----------------------------
# GENERATE REPORT
# ----------------------------
@app.route("/generate-report", methods=["POST"])
@limiter.limit("30 per minute")
def generate_report():
    data = request.json

    if not data:
        return jsonify({"error": "Request body required"}), 400

    role = data.get("role")
    permissions = data.get("permissions")

    if (
        not role
        or not permissions
        or not isinstance(role, str)
        or not isinstance(permissions, str)
        or not is_safe_input(role)
        or not is_safe_input(permissions)
    ):
        return jsonify({"error": "Invalid or unsafe input"}), 400

    try:
        prompt = load_prompt(
            "generate_report_prompt.txt",
            role=role,
            permissions=permissions,
            generated_at=datetime.utcnow().isoformat()
        )
    except FileNotFoundError:
        return jsonify({"error": "Prompt template not found"}), 500

    response = client.generate(prompt)

    if not response:
        return jsonify({
            "error": "AI service unavailable",
            "is_fallback": True
        }), 500

    cleaned = clean_ai_json(response)
    try:
        parsed = json.loads(cleaned)
        return jsonify(parsed)
    except Exception:
        return jsonify({
            "error": "Invalid JSON from AI",
            "raw_response": response,
            "is_fallback": True
        }), 500


# ----------------------------
# HEALTH
# ----------------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "model": "llama-3.3-70b-versatile",
        "service": "ai-service",
        "timestamp": datetime.utcnow().isoformat()
    })


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)