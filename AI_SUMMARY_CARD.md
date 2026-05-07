# AI Service — Summary Card
## Role & Permission Manager | Demo Day 9 May 2026

---

## What It Does
AI-powered microservice that describes roles, recommends 
permissions, and generates security reports using LLaMA 3.3.

---

## 3 Endpoints

| Endpoint | Method | Input | Output |
|----------|--------|-------|--------|
| /describe | POST | role name | Text description of role |
| /recommend | POST | role name | 3 JSON permission recommendations |
| /generate-report | POST | role + permissions | Full structured security report |
| /health | GET | none | Service status + model info |

---

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python 3.11 | Language |
| Flask 3.x | Web framework |
| Groq API | AI model hosting |
| LLaMA 3.3 70b | AI model |
| flask-limiter | Rate limiting (30 req/min) |
| pytest | 9 unit tests, all passing |

---

## Security Features
- ✅ Prompt injection blocking
- ✅ Input validation on all endpoints
- ✅ Rate limiting — 30 requests/min per IP
- ✅ Fallback response if AI unavailable
- ✅ No PII sent to external AI

---

## GitHub
https://github.com/tecsxpert/role-permission-manager

---

## Test Results
- 9/9 pytest unit tests passing
- AI quality score: 5.0/5 across all endpoints