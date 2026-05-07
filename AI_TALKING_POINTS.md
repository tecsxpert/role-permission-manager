# AI Talking Points Card
## Presenter: Mrinali | Demo Day 9 May 2026

---

## What is Groq?
Groq is a cloud platform that runs AI models extremely fast.
We use their free tier — no credit card, no cost.
It's like a superfast brain we can call via API.

## What is LLaMA 3.3?
LLaMA 3.3 is an open-source AI model made by Meta.
It has 70 billion parameters — making it very powerful.
We use the "versatile" version which is good at 
structured tasks like generating JSON.

## How do our prompts work?
We store prompt templates as text files in a prompts/ folder.
When a request comes in, we fill in the role name and 
send it to Groq. The AI reads the template and generates 
a response based on its RBAC knowledge.

## Why Flask?
Flask is lightweight and perfect for microservices.
It starts in seconds and handles our 3 endpoints cleanly.
It connects to the Java Spring Boot backend via REST.

---

## Security Talking Points

**If asked "How do you prevent prompt injection?"**
"We check every input against a list of blocked keywords 
like 'ignore previous' and 'bypass'. If any are found, 
we return a 400 error before the AI ever sees the input."

**If asked "What happens if Groq goes down?"**
"Every AI call is wrapped in a try/except with 3 retries 
and exponential backoff. If all retries fail, we return 
a fallback response with is_fallback: true so the app 
never crashes."

**If asked "How do you prevent API abuse?"**
"We use flask-limiter to cap requests at 30 per minute 
per IP address. Anything above that gets a 429 response."

**If asked "Is user data sent to Groq?"**
"No. We only send the role name and permission strings. 
No usernames, emails, or any personal data ever leaves 
our system."