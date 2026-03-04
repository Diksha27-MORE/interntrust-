# InternTrust Quick Reference Guide

## ⚡ Quick Start (2 minutes)

```bash
# 1. Activate virtual environment
$ cd InternTrust
$ venv\Scripts\activate  # Windows
$ source venv/bin/activate  # macOS/Linux

# 2. Install dependencies (first time only)
$ pip install -r requirements.txt

# 3. Run server
$ cd backend
$ python app.py

# 4. Server is running at http://localhost:5000
```

## 🔌 Quick API Test

### Using cURL
```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Junior Developer",
    "description": "Join our team...",
    "email": "hr@company.com",
    "website": "https://company.com",
    "company_name": "Company Inc"
  }'
```

### Using Python
```python
import requests

response = requests.post("http://localhost:5000/analyze", json={
    "title": "Junior Developer",
    "description": "Join our team...",
    "email": "hr@company.com",
    "website": "https://company.com",
    "company_name": "Company Inc"
})

print(response.json())
```

## 📁 File Structure Quick Map

```
backend/
  app.py                    ← Flask server (main entry point)
  config.py                 ← Configuration
  models/
    model_loader.py         ← BERT model management
  services/
    text_analyzer.py        ← Text similarity detector
    email_checker.py        ← Email risk inspector
    url_checker.py          ← URL validator
    urgency_detector.py     ← Scam tactic finder
  engine/
    risk_engine.py          ← Combines all signals (main logic)
  utils/
    logger.py               ← Logging utilities
    validators.py           ← Input validation
```

## 🔧 Common Development Tasks

### Run Tests
```bash
cd InternTrust
python example_usage.py
```

### Add New Detector
```bash
# 1. Create services/new_detector.py
# 2. Add to engine/risk_engine.py:
#    - Import NewDetector
#    - self.new_detector = NewDetector()
#    - Add analysis method
#    - Update WEIGHTS dict
#    - Include in analyze() method
```

### Debug Mode
```python
# In app.py:
app.run(debug=True)  # Auto-reload on file changes
```

### Add Logging
```python
from utils.logger import ServiceLogger
logger = ServiceLogger("YourService")
logger.info("Message")
logger.error("Error message")
```

## 🎯 Key Classes

| Class | File | Purpose |
|-------|------|---------|
| `RiskEngine` | engine/risk_engine.py | Main orchestrator |
| `TextAnalyzer` | services/text_analyzer.py | BERT-based detection |
| `EmailChecker` | services/email_checker.py | Email validation |
| `URLChecker` | services/url_checker.py | URL validation |
| `UrgencyDetector` | services/urgency_detector.py | Tactic detection |
| `ModelLoader` | models/model_loader.py | Model management |
| `Config` | config.py | Configuration |

## 📊 Risk Scoring Weights

```
Text Analyzer:      40%  (BERT embeddings)
Email Checker:      20%  (Domain, username analysis)
URL Checker:        20%  (TLD, reachability)
Urgency Detector:   10%  (Scam tactic phrases)
Company Validation: 10%  (Company checks)
                   -----
Total:             100%
```

## 🚨 Risk Levels

| Level | Range | Action |
|-------|-------|--------|
| Low | 0-35 | Safe, proceed normally |
| Medium | 35-70 | Verify manually |
| High | 70-100 | Likely scam, avoid |

## 🔍 Fraud Detection Signals

### Text (40%)
Detects by similarity to scam patterns using BERT embeddings

### Email (20%)
- Disposable domains (tempmail, guerrillamail, etc.)
- Random usernames
- Domain mismatch with company

### URL (20%)
- Suspicious TLDs (.xyz, .click, .top, etc.)
- Unreachable websites
- Temporary domain patterns

### Urgency (10%)
- Limited seats
- Immediate joining required
- Registration/processing fees
- High pay, no experience
- Too-good-to-be-true offers

### Company (10%)
- Missing company name
- Invalid company format
- (Future: Database validation)

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Port in use | `netstat -ano \| findstr :5000` (Windows) |
| Module not found | `pip install -r requirements.txt` |
| Model hanging | Normal (first run 2-5 min), download ~500MB |
| Out of memory | Change device="cpu" in models/model_loader.py |
| Import errors | Ensure running from inside backend/ directory |

## 📚 Documentation Map

| File | Contents |
|------|----------|
| README.md | Overview and features |
| SETUP_GUIDE.md | Installation, setup, development |
| API_DOCUMENTATION.md | Complete API reference |
| PROJECT_OVERVIEW.md | Architecture and design |
| example_usage.py | Working code examples |
| This file | Quick reference |

## ⚙️ Configuration

Edit `backend/config.py` for:
- Debug mode
- Risk thresholds
- Model settings
- URL timeout
- GPU usage

Or set environment variables (use `.env` file):
```
FLASK_ENV=development
API_PORT=5000
NLP_MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
USE_GPU=True
LOW_RISK_THRESHOLD=35
MEDIUM_RISK_THRESHOLD=70
```

## 🚀 Production Deployment

```bash
# Install gunicorn
pip install gunicorn

# Run with 4 workers
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or use docker
docker build -t interntrust .
docker run -p 5000:5000 interntrust
```

## 📡 API Endpoints Summary

```
GET    /               → API info
GET    /health         → Health check
POST   /analyze        → Main analysis endpoint
```

## 💡 Tips & Tricks

1. **Batch processing?** Use a loop with 0.1s delay between requests
2. **Testing?** Run `python example_usage.py` for sample data
3. **Debugging?** Add `logger.info()` statements
4. **Performance?** Use GPU if available (auto-detected)
5. **Caching?** Model loads once, stays in memory

## 🔗 Quick Links

- API Endpoint: `http://localhost:5000/analyze`
- Health Check: `http://localhost:5000/health`
- BERT Model: `sentence-transformers/all-MiniLM-L6-v2`
- Documentation: See README.md

## ✅ Checklist for New Developers

- [ ] Read README.md
- [ ] Run SETUP_GUIDE.md steps
- [ ] Start server: `python backend/app.py`
- [ ] Run example: `python example_usage.py`
- [ ] Try API with cURL
- [ ] Review PROJECT_OVERVIEW.md
- [ ] Read API_DOCUMENTATION.md
- [ ] Explore code comments

---

**Version:** 1.0.0  
**Last Updated:** March 4, 2026

For full documentation, see [README.md](README.md)
