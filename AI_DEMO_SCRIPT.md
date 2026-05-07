# AI Demo Script — Day 14
## Presenter: Mrinali (AI Dev 2)
## Time: 1.5 minutes

---

## Step 1 — /describe (20 seconds)

**Say:** "Let me show you the AI describe endpoint. 
I'll send it a role name and it returns a full description."

**Input:**
```json
{"role": "Admin"}
```

**Expected Output:**
```json
{
  "role": "Admin",
  "description": "The Admin role is responsible for managing 
  all users, permissions, and system configurations...",
  "generated_at": "2026-05-09T10:00:00"
}
```

**Say:** "The AI generated that description instantly using 
LLaMA 3.3 running on Groq."

---

## Step 2 — /recommend (25 seconds)

**Say:** "Now let me show you AI-powered permission 
recommendations."

**Input:**
```json
{"role": "HR Manager"}
```

**Expected Output:**
```json
{
  "role": "HR Manager",
  "recommendations": [
    {
      "action_type": "READ",
      "description": "Can view employee records",
      "priority": "HIGH"
    },
    {
      "action_type": "WRITE", 
      "description": "Can update employee details",
      "priority": "MEDIUM"
    },
    {
      "action_type": "DELETE",
      "description": "Can archive inactive employees",
      "priority": "LOW"
    }
  ]
}
```

**Say:** "It returns exactly 3 structured recommendations 
with action type and priority — ready for the frontend to display."

---

## Step 3 — /generate-report (25 seconds)

**Say:** "Finally, the generate-report endpoint creates a 
full security report for any role."

**Input:**
```json
{
  "role": "Finance Officer",
  "permissions": "READ, WRITE"
}
```

**Expected Output:**
```json
{
  "title": "Security Report for Finance Officer",
  "summary": "...",
  "overview": "...",
  "key_items": ["...", "..."],
  "recommendations": ["...", "..."],
  "generated_at": "2026-05-09T10:00:00"
}
```

**Say:** "This structured report can be exported or 
displayed directly in the dashboard."

---

## Step 4 — /health (10 seconds)

**Say:** "We also have a health endpoint to confirm 
the AI service is running."

**Input:** GET http://localhost:5000/health

**Expected Output:**
```json
{
  "status": "ok",
  "model": "llama-3.3-70b-versatile",
  "service": "ai-service",
  "timestamp": "2026-05-09T10:00:00"
}
```

---

## 60-Second Tech Explanation

"Our AI service is built with Flask, a lightweight Python 
web framework. It connects to Groq's API which runs the 
LLaMA 3.3 70 billion parameter model — completely free 
with no credit card needed.

When a request comes in, we first validate and sanitise 
the input to block prompt injection attacks. Then we load 
a prompt template from a file, inject the role name, and 
send it to Groq. The response comes back in under 2 seconds 
and we return it as structured JSON.

If the AI fails for any reason, we return a fallback 
response so the app never crashes."