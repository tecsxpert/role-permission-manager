import requests
import json

BASE_URL = "http://localhost:5000"

test_roles = [
    "Admin",
    "Read-only User",
    "Super Admin",
    "Auditor",
    "Developer",
    "HR Manager",
    "Finance Officer",
    "Guest",
    "Support Agent",
    "Database Administrator"
]

def score_response(response_text):
    if not response_text:
        return 0
    if len(str(response_text)) < 20:
        return 1
    if len(str(response_text)) < 50:
        return 2
    return 5  # let you manually adjust

print("=" * 60)
print("AI QUALITY REVIEW — Day 10")
print("=" * 60)

# ----------------------------
# TEST /describe
# ----------------------------
print("\n📋 ENDPOINT: /describe")
print("-" * 40)
describe_scores = []

for role in test_roles:
    response = requests.post(f"{BASE_URL}/describe",
        json={"role": role}
    )
    data = response.json()
    description = data.get("description", "")
    score = score_response(description)
    describe_scores.append(score)
    print(f"Role: {role}")
    print(f"Response: {description[:100]}...")
    print(f"Score: {score}/5")
    print()

avg_describe = sum(describe_scores) / len(describe_scores)
print(f"✅ /describe Average Score: {avg_describe:.1f}/5")

# ----------------------------
# TEST /recommend
# ----------------------------
print("\n📋 ENDPOINT: /recommend")
print("-" * 40)
recommend_scores = []

for role in test_roles:
    response = requests.post(f"{BASE_URL}/recommend",
        json={"role": role}
    )
    data = response.json()
    recommendations = data.get("recommendations", "")
    score = score_response(recommendations)
    recommend_scores.append(score)
    print(f"Role: {role}")
    print(f"Response: {str(recommendations)[:100]}...")
    print(f"Score: {score}/5")
    print()

avg_recommend = sum(recommend_scores) / len(recommend_scores)
print(f"✅ /recommend Average Score: {avg_recommend:.1f}/5")

# ----------------------------
# TEST /generate-report
# ----------------------------
print("\n📋 ENDPOINT: /generate-report")
print("-" * 40)
report_scores = []

for role in test_roles:
    response = requests.post(f"{BASE_URL}/generate-report",
        json={"role": role, "permissions": "READ, WRITE, DELETE"}
    )
    data = response.json()
    score = score_response(data)
    report_scores.append(score)
    print(f"Role: {role}")
    print(f"Response keys: {list(data.keys())}")
    print(f"Score: {score}/5")
    print()

avg_report = sum(report_scores) / len(report_scores)
print(f"✅ /generate-report Average Score: {avg_report:.1f}/5")

# ----------------------------
# SUMMARY
# ----------------------------
print("\n" + "=" * 60)
print("QUALITY REVIEW SUMMARY")
print("=" * 60)
print(f"/describe average:       {avg_describe:.1f}/5")
print(f"/recommend average:      {avg_recommend:.1f}/5")
print(f"/generate-report average:{avg_report:.1f}/5")
overall = (avg_describe + avg_recommend + avg_report) / 3
print(f"Overall average:         {overall:.1f}/5")
if overall >= 4:
    print("✅ PASSED — Quality target met (>= 4/5)")
else:
    print("❌ FAILED — Prompts need improvement")