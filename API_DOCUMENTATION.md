# InternTrust API Documentation

Complete API reference for the InternTrust Fraud Detection Backend.

## Base URL

```
http://localhost:5000
```

## Authentication

Currently, no authentication is required. For production deployment, implement API key authentication.

## Response Format

All responses are in JSON format with consistent structure.

### Success Response

```json
{
  "success": true,
  "data": {
    // Response data here
  }
}
```

### Error Response

```json
{
  "success": false,
  "error": "Error message here"
}
```

## Endpoints

### 1. Health Check

**Endpoint:** `GET /health`

**Description:** Check if API is running and healthy.

**Parameters:** None

**Response:**

```json
{
  "status": "healthy",
  "service": "InternTrust Fraud Detection"
}
```

**Status Code:** 200

**Example:**
```bash
curl http://localhost:5000/health
```

---

### 2. Home/Information

**Endpoint:** `GET /`

**Description:** Get API information and status.

**Parameters:** None

**Response:**

```json
{
  "status": "success",
  "message": "InternTrust Fraud Detection Engine Running!",
  "version": "1.0.0"
}
```

**Status Code:** 200

**Example:**
```bash
curl http://localhost:5000/
```

---

### 3. Analyze Job Posting (Main Endpoint)

**Endpoint:** `POST /analyze`

**Description:** Analyze a job posting or internship offer for fraud indicators.

#### Request

**Content-Type:** `application/json`

**Required Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `title` | string | Job title or posting headline |
| `description` | string | Full job description/posting text |
| `email` | string | Contact email from posting |
| `website` | string | Company website or posting URL |

**Optional Parameters:**

| Parameter | Type | Description | Default |
|-----------|------|-------------|---------|
| `company_name` | string | Official company name for validation | "" |

**Request Example:**

```json
{
  "title": "Junior Data Scientist - Remote",
  "description": "We're looking for a talented data scientist to join our growing team. Work on cutting-edge machine learning projects. Competitive salary and benefits package. Apply now!",
  "email": "hr@datateam.com",
  "website": "https://datateam.com",
  "company_name": "DataTeam Inc"
}
```

#### Response

**Status Code:** 200

**Response Body:**

```json
{
  "success": true,
  "data": {
    "final_risk_score": 25.50,
    "risk_level": "Low",
    "confidence": 25.50,
    "signals": {
      "text": {
        "score": 15.00,
        "weight": 0.4,
        "description": "Similarity to known scam patterns"
      },
      "email": {
        "score": 0.0,
        "weight": 0.2,
        "description": "Email address risk assessment"
      },
      "url": {
        "score": 30.0,
        "weight": 0.2,
        "description": "Website URL and domain reputation"
      },
      "urgency": {
        "score": 50.0,
        "weight": 0.1,
        "description": "Pressure and urgency tactics detected"
      },
      "company": {
        "score": 0.0,
        "weight": 0.1,
        "description": "Company validation and legitimacy"
      }
    }
  }
}
```

#### Response Field Descriptions

**Root Level:**
- `success`: Boolean indicating successful analysis
- `data`: Analysis results object

**Data Object:**
- `final_risk_score`: Weighted combination of all signals (0-100)
- `risk_level`: Overall risk assessment ("Low", "Medium", "High")
- `confidence`: Confidence percentage of the assessment
- `signals`: Individual signal scores and details

**Signal Objects (text, email, url, urgency, company):**
- `score`: Risk score from 0-100 for this signal
- `weight`: Weight of this signal in final calculation (0.0-1.0)
- `description`: Human-readable description of what this signal measures

#### Risk Level Guidelines

| Risk Level | Score Range | Recommendation |
|-----------|-------------|-----------------|
| **Low** | 0-35 | Generally safe, proceed with standard vetting |
| **Medium** | 35-70 | Warning signs detected, conduct additional verification |
| **High** | 70-100 | Strong fraud indicators, likely scam, avoid |

#### Error Responses

**Missing Required Fields (400):**

```json
{
  "error": "Missing required fields",
  "missing_fields": ["website"],
  "success": false
}
```

**Empty Required Fields (400):**

```json
{
  "error": "Required fields cannot be empty",
  "success": false
}
```

**Server Error (500):**

```json
{
  "error": "Error message describing what went wrong",
  "success": false
}
```

#### Examples

**cURL - Safe Job Posting:**

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Software Engineer - Remote",
    "description": "Join our engineering team. We value innovation and collaboration. Competitive compensation. Send resume to careers@company.com",
    "email": "careers@company.com",
    "website": "https://company.com",
    "company_name": "Tech Company Inc"
  }'
```

**cURL - Suspicious Job Posting:**

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "title": "EASY MONEY - Work from Home!",
    "description": "Limited seats! Pay just $99 registration fee to get started. Immediate joining. Earn $5000 per month from home. No experience needed. Guaranteed job offer. Apply immediately!",
    "email": "noreply@tempmail.com",
    "website": "https://scam-site.xyz",
    "company_name": ""
  }'
```

**Python - Using requests:**

```python
import requests
import json

url = "http://localhost:5000/analyze"

payload = {
    "title": "Data Analyst",
    "description": "Analyze business data and create reports...",
    "email": "analytics@company.com",
    "website": "https://company.com",
    "company_name": "Analytics Pro"
}

response = requests.post(url, json=payload)
result = response.json()

if result['success']:
    data = result['data']
    print(f"Risk Score: {data['final_risk_score']}")
    print(f"Risk Level: {data['risk_level']}")
    print(f"Confidence: {data['confidence']}%")
else:
    print(f"Error: {result['error']}")
```

**Python - Batch Processing:**

```python
import requests
import csv

jobs = [
    {"title": "Job 1", "description": "...", "email": "...", "website": "..."},
    {"title": "Job 2", "description": "...", "email": "...", "website": "..."},
]

url = "http://localhost:5000/analyze"
results = []

for job in jobs:
    response = requests.post(url, json=job)
    if response.status_code == 200:
        result = response.json()
        results.append({
            'title': job['title'],
            'risk_score': result['data']['final_risk_score'],
            'risk_level': result['data']['risk_level']
        })

# Save results
with open('results.csv', 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['title', 'risk_score', 'risk_level'])
    writer.writeheader()
    writer.writerows(results)
```

---

## Signal Descriptions

### Text Analyzer (40% weight)

**What it measures:** Similarity of job description to known scam patterns.

**Scam patterns detected:**
- "Pay registration fee to get internship"
- "Guaranteed job offer without interview"
- "Immediate joining with high salary no experience required"
- "Limited seats apply fast"
- "Work from home and earn huge money instantly"

**Score:** 0-100 based on BERT embedding similarity
**How it works:** Uses sentence-transformers (BERT) to convert text to embeddings and measure cosine similarity to known scam patterns.

### Email Checker (20% weight)

**What it measures:** Suspicious patterns in contact email address.

**Red flags detected:**
- **Disposable domains:** tempmail.com, guerrillamail.com, 10minutemail.com, etc.
- **Random usernames:** Numbers only (user123456) or very few vowels (akjsdhaksjd)
- **Domain mismatch:** Email domain doesn't match company name

**Score:** 0-100 based on number of red flags detected
**Examples:**
- ✓ Safe: hr@google.com (legitimate domain)
- ⚠️ Suspicious: hiring@tempmail.com (disposable domain)
- ⚠️ Suspicious: user12345@company.com (random numbers)

### URL Checker (20% weight)

**What it measures:** Website legitimacy and reachability.

**Red flags detected:**
- **Suspicious TLDs:** .xyz, .click, .top, .tk, .ml, .ga, .cf, .stream, .win, .bid, .download, .review
- **Unreachable:** Website doesn't respond to HTTP requests
- **Temporary patterns:** Domains named "temp", "test", "demo", "staging"

**Score:** 0-100 based on red flags found
**Examples:**
- ✓ Safe: https://google.com (legitimate TLD, reachable)
- ⚠️ Suspicious: https://scam.xyz (suspicious TLD)
- ⚠️ Suspicious: https://temp-site.com (temporary domain name)

### Urgency Detector (10% weight)

**What it measures:** High-pressure sales tactics and urgency phrases.

**Red flags detected:**
- **Limited seats:** "Limited seats", "Only 5 positions", "Fill immediately"
- **Immediate joining:** "Immediate joining", "Start ASAP", "Join today"
- **Registration fee:** "Registration fee", "Processing fee", "Pay to join"
- **Income pressure:** "Earn huge money", "Quick money", "No experience needed"
- **Too good:** "Work from home", "Easy job", "No interview", "Guaranteed offer"

**Score:** 0-100 based on patterns found
**Bonus:** Multiple patterns increase risk (2+ patterns = additional 10+)

### Company Validation (10% weight)

**What it measures:** Company legitimacy (placeholder for future integration).

**Current features:**
- Checks if company name is provided
- Validates company name format and length

**Future features:**
- Integration with company databases
- Google/LinkedIn company verification
- Business registration check

---

## Request/Response Examples

### Complete Workflow Example

**1. Receive user submission**
```
User submits job posting details
```

**2. Call API**
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d @job_posting.json
```

**3. Get analysis results**
```json
{
  "success": true,
  "data": {
    "final_risk_score": 68.75,
    "risk_level": "Medium",
    ...
  }
}
```

**4. Display results to user**
```
⚠️ Medium Risk Detected
Score: 68.75/100

This posting shows some warning signs. Please verify:
- Several urgency tactics detected
- Email domain may be suspicious
- Website uses non-standard TLD

Recommendation: Contact company directly before proceeding
```

---

## Rate Limiting & Performance

**Current Limits:** None (implement for production)

**Typical Response Times:**
- Model load (first request): 3-5 seconds
- Subsequent requests: 100-200ms

**Concurrent Requests:** Flask can handle 10+ concurrent requests with default settings

**Recommended Production Setup:**
- Use Gunicorn with 4+ workers
- Add nginx reverse proxy
- Implement rate limiting (100 requests/minute per IP)
- Add request queuing for high load

---

## Error Handling

### HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success - Analysis completed |
| 400 | Bad Request - Missing/invalid fields |
| 500 | Server Error - Internal server error |

### Common Errors

**400 - Missing Fields:**
```json
{
  "error": "Missing required fields",
  "missing_fields": ["email"],
  "success": false
}
```

**400 - Empty Fields:**
```json
{
  "error": "Required fields cannot be empty",
  "success": false
}
```

**500 - Unhandled Error:**
```json
{
  "error": "Detailed error message",
  "success": false
}
```

---

## Webhooks (Planned)

Future version will support webhooks for async processing:

```json
{
  "webhook_url": "https://your-app.com/callback",
  "title": "Job Title",
  "description": "...",
  "email": "...",
  "website": "..."
}
```

Result will be POSTed to webhook_url when ready.

---

## Batch Processing (Planned)

Future version will support batch analysis:

```bash
POST /analyze/batch
Content-Type: application/json

{
  "jobs": [
    {"title": "Job 1", ...},
    {"title": "Job 2", ...},
    ...
  ]
}
```

---

## Best Practices

### 1. Input Validation
Always validate inputs before sending:
- URLs should start with http:// or https://
- Emails should have @ and valid domain
- Description should be 10-1000 characters
- Title should be 3-200 characters

### 2. Error Handling
Handle all possible response codes:
```python
response = requests.post(url, json=payload)
if response.status_code == 200:
    # Process success
elif response.status_code == 400:
    # Handle validation error
else:
    # Handle server error
```

### 3. Caching
Cache results to avoid re-analyzing same posting:
```python
cache = {}
posting_id = hash(posting)
if posting_id in cache:
    return cache[posting_id]
```

### 4. Async Processing
For high volume, use async/background jobs:
```python
from celery import Celery
task = analyze_job.delay(job_data)
```

### 5. Rate Limiting
Implement client-side rate limiting:
```python
import time
for job in jobs:
    result = requests.post(url, json=job)
    time.sleep(0.1)  # 100ms between requests
```

---

## Changelog

### Version 1.0.0 (Current)
- ✓ Text analysis with BERT embeddings
- ✓ Email validation
- ✓ URL checking
- ✓ Urgency detection
- ✓ Weighted risk engine
- ✓ Comprehensive error handling

### Version 1.1.0 (Planned)
- Company verification API integration
- Batch analysis endpoint
- Webhook support
- Rate limiting
- Request caching

### Version 2.0.0 (Future)
- Machine learning model training
- Pattern learning from new data
- Advanced NLP analysis
- Phone number validation
- IP geolocation checks

---

## Support & Contact

For API issues or feature requests, please refer to the project README and SETUP_GUIDE documents.
