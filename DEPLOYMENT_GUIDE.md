# InternTrust Deployment & Installation Guide

## 📦 Complete System Overview

InternTrust is a full-stack fraud detection application consisting of:
- **Backend**: Flask REST API with NLP-based fraud detection
- **Frontend**: Single-page web application for user interaction
- **Models**: BERT embeddings for advanced text analysis
- **Database**: Local storage (demo) / PostgreSQL (production)

---

## 🔧 System Requirements

### Minimum Requirements
- **OS**: Windows 10+, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.8+
- **RAM**: 4GB minimum (8GB recommended)
- **Disk Space**: 2GB (1GB for BERT model)
- **GPU**: Optional (recommended for production)

### Hardware Recommendations

| Use Case | CPU | RAM | SSD | Time to Load Model |
|----------|-----|-----|-----|-------------------|
| Development | 4 cores | 8GB | 256GB | 3-5 min (first) |
| Production | 8+ cores | 16GB | 512GB | <100ms (cached) |
| High Volume | 16+ cores | 32GB+ | NVMe | <50ms |

---

## 📥 Installation Guide

### Step 1: Clone/Setup Repository

```bash
# Navigate to your workspace
cd C:\Users\Techi\OneDrive\Desktop

# Create project directory (if not exists)
mkdir InternTrust
cd InternTrust
```

### Step 2: Create Python Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Navigate to backend directory
cd backend

# Install required packages
pip install flask==2.3.3
pip install sentence-transformers==2.2.2
pip install torch==2.0.1
pip install scikit-learn==1.3.0
pip install requests==2.31.0
pip install tldextract==3.5.0
pip install flask-cors==4.0.0

# Or install all at once
pip install -r requirements.txt
```

### Create requirements.txt

If you don't have `requirements.txt`, create it:

```bash
# In backend/ directory
pip freeze > requirements.txt
```

**Expected requirements.txt:**
```
flask==2.3.3
sentence-transformers==2.2.2
torch==2.0.1
numpy==1.24.3
scikit-learn==1.3.0
requests==2.31.0
tldextract==3.5.0
flask-cors==4.0.0
```

### Step 4: Verify Installation

```bash
# Test Python imports
python -c "import flask; import torch; import sklearn; print('All imports OK!')"

# Check versions
python --version
pip list | grep -i flask
```

---

## 🚀 Running the Application

### Option A: Development Mode (Windows)

```bash
# From InternTrust/ directory
cd backend
python app.py
```

**Output should show:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

**Then open browser:**
```
http://localhost:5000
```

### Option B: Development Mode (macOS/Linux)

```bash
cd backend
python3 app.py
```

---

## 📋 Initial Setup Checklist

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip list`)
- [ ] Backend starts without errors
- [ ] Frontend loads in browser
- [ ] Can create test account
- [ ] Can analyze test job
- [ ] Results display correctly

---

## 🔍 Troubleshooting Installation

### Error: "Port 5000 already in use"

```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (Windows)
taskkill /PID <PID> /F

# Or use different port
set FLASK_PORT=5001
python app.py
```

### Error: "ModuleNotFoundError: No module named 'torch'"

```bash
# Reinstall PyTorch
pip install torch --index-url https://download.pytorch.org/whl/cpu

# If using GPU (NVIDIA CUDA 11.8)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
```

### Error: "BERT model download fails"

```bash
# Model auto-downloads on first use
# Requires internet connection
# Takes 3-5 minutes on first run

# Manual download:
python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"
```

### Error: "Out of Memory"

```bash
# Use CPU instead of GPU
# This should happen automatically, but to force:
# Set environment variable before running

# Windows
set PYTORCH_CUDA_ENABLED=False

# macOS/Linux
export PYTORCH_CUDA_ENABLED=False
```

---

## 🏢 Production Deployment

### Option 1: Production with Gunicorn (Recommended)

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn (4 workers)
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

### Option 2: Docker Deployment

**Create Dockerfile:**

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy files
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .
COPY frontend/ ./frontend/

# Expose port
EXPOSE 5000

# Run app
CMD ["python", "app.py"]
```

**Build and run Docker:**

```bash
# Build image
docker build -t interntrust:latest .

# Run container
docker run -p 5000:5000 \
  -e FLASK_ENV=production \
  -e PYTHONUNBUFFERED=1 \
  interntrust:latest

# Access at http://localhost:5000
```

### Option 3: Cloud Deployment

#### Heroku Deployment

```bash
# Install Heroku CLI
npm install -g heroku

# Login
heroku login

# Create app
heroku create your-app-name

# Add buildpack
heroku buildpacks:add heroku/python

# Set environment
heroku config:set FLASK_ENV=production

# Deploy
git push heroku main

# View logs
heroku logs --tail
```

**Create Procfile:**
```
web: gunicorn -w 4 -b 0.0.0.0:$PORT --timeout 120 backend.app:app
```

#### AWS EC2 Deployment

```bash
# 1. Launch Ubuntu 20.04 LTS instance
# 2. SSH into instance
ssh -i key.pem ubuntu@your-instance-ip

# 3. Install dependencies
sudo apt-get update
sudo apt-get install -y python3.10 python3-pip python3-venv nginx
sudo apt-get install -y build-essential

# 4. Clone repository
git clone https://github.com/your-repo/InternTrust.git
cd InternTrust

# 5. Setup virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt

# 6. Test run
python3 backend/app.py

# 7. Configure Gunicorn service
sudo nano /etc/systemd/system/interntrust.service
```

**Service file content:**
```ini
[Unit]
Description=InternTrust Flask Application
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/InternTrust
ExecStart=/home/ubuntu/InternTrust/venv/bin/gunicorn \
    -w 4 \
    -b 127.0.0.1:5000 \
    --timeout 120 \
    backend.app:app

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
sudo systemctl enable interntrust
sudo systemctl start interntrust
sudo systemctl status interntrust
```

#### Google Cloud Run

```bash
# Create Dockerfile (see above)
# Build and push to Container Registry

gcloud builds submit --tag gcr.io/PROJECT-ID/interntrust:latest

# Deploy to Cloud Run
gcloud run deploy interntrust \
    --image gcr.io/PROJECT-ID/interntrust:latest \
    --platform managed \
    --region us-central1 \
    --memory 2Gi \
    --timeout 120s
```

---

## 🔐 Security Configuration for Production

### 1. Environment Variables

**Create .env file:**
```
FLASK_ENV=production
FLASK_DEBUG=False
SECRET_KEY=your-secret-key-here-min-32-chars
DATABASE_URL=postgresql://user:password@host:5432/interntrust
CORS_ORIGINS=https://yourdomain.com
API_RATE_LIMIT=100/hour
```

**Load in app.py:**
```python
from dotenv import load_dotenv
load_dotenv()
```

### 2. HTTPS/SSL Configuration

```bash
# Install Certbot (Let's Encrypt)
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d yourdomain.com

# Auto-renewal
sudo certbot renew --dry-run
```

### 3. Database Configuration

**Install PostgreSQL:**
```bash
pip install psycopg2-binary
```

**Update app.py for production DB:**
```python
import os
DATABASE_URL = os.environ.get('DATABASE_URL', 'sqlite:///demo.db')
```

### 4. Reverse Proxy Setup (Nginx)

**Create nginx config:**
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

```bash
# Enable config
sudo ln -s /etc/nginx/sites-available/interntrust /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## 📊 Performance Optimization

### 1. Model Caching

```python
# app.py - Model loads once on startup
from models.model_loader import load_model

model = load_model()  # Loads once, reused for all requests
```

### 2. Request Caching

```bash
pip install flask-caching
```

```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/analyze', methods=['POST'])
@cache.cached(timeout=3600)  # Cache for 1 hour
def analyze():
    # Analysis logic
```

### 3. Database Indexing

For production with PostgreSQL:

```sql
CREATE INDEX idx_analysis_user ON analyses(user_id);
CREATE INDEX idx_analysis_created ON analyses(created_at);
```

### 4. Load Balancing

```bash
# Use multiple Gunicorn workers
gunicorn -w 8 --worker-class gthread \
    --threads 2 -b 0.0.0.0:5000 \
    backend.app:app
```

---

## 📈 Monitoring & Logging

### Application Logging

```python
# Add to app.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

### Server Monitoring

```bash
# Install monitoring tools
pip install prometheus-client Flask-Prometheus

# Or use external services:
# - New Relic
# - Datadog
# - Sentry (error tracking)
```

---

## 🔄 Continuous Deployment

### GitHub Actions Example

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to Production

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Deploy to server
        run: |
          ssh -i ${{ secrets.DEPLOY_KEY }} ubuntu@${{ secrets.SERVER_IP }} \
            'cd InternTrust && git pull && venv/bin/pip install -r requirements.txt && systemctl restart interntrust'
```

---

## 🧪 Testing Before Production

### Functional Testing

```bash
# Test API endpoint
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Software Engineer",
    "description": "Join our team...",
    "email": "jobs@company.com",
    "website": "https://company.com",
    "company_name": "Company Inc"
  }'
```

### Load Testing

```bash
pip install locust

# Create locustfile.py
# Run: locust -f locustfile.py
```

### Security Testing

```bash
# Check for vulnerabilities
pip install safety
safety check

# SQL injection scanning
pip install sqlmap

# OWASP Top 10 checks
pip install bandit
bandit -r backend/
```

---

## 📝 Maintenance

### Regular Tasks

- [ ] Check logs weekly for errors
- [ ] Monitor disk space monthly
- [ ] Update dependencies quarterly
- [ ] Backup database daily
- [ ] Review security patches
- [ ] Performance profiling monthly

### Backup & Recovery

```bash
# Database backup (PostgreSQL)
pg_dump interntrust > backup_$(date +%Y%m%d).sql

# Restore
psql interntrust < backup_20240304.sql

# File backup
tar -czf interntrust_backup_$(date +%Y%m%d).tar.gz InternTrust/
```

---

## 🆘 Emergency Recovery

### Clear Cache & Restart

```bash
# Clear Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -name "*.pyc" -delete

# Restart service
sudo systemctl restart interntrust
sudo systemctl status interntrust
```

### Rollback to Previous Version

```bash
git log --oneline  # Find previous version
git revert <commit-hash>  # Revert changes
git push
```

---

## 📚 Documentation Files

- **README_FRONTEND.md** - Frontend user guide
- **API_DOCUMENTATION.md** - Backend API reference
- **ARCHITECTURE.md** - System architecture documentation

---

## 🎯 Deployment Checklist

### Pre-Deployment
- [ ] All tests passing
- [ ] No console errors
- [ ] Security scan complete
- [ ] Database backed up
- [ ] Performance baseline established

### Deployment
- [ ] Pull latest code
- [ ] Install dependencies
- [ ] Run migrations (if needed)
- [ ] Start services
- [ ] Test smoke tests
- [ ] Monitor logs

### Post-Deployment
- [ ] Monitor error rates
- [ ] Check response times
- [ ] Verify database integrity
- [ ] Test critical features
- [ ] Set up monitoring alerts

---

## 🚀 Quick Start Commands

```bash
# Development
cd backend && python app.py

# Production (Gunicorn)
gunicorn -w 4 -b 0.0.0.0:5000 backend.app:app

# Docker
docker build -t interntrust . && docker run -p 5000:5000 interntrust

# Testing
pytest backend/tests/

# Monitoring
tail -f app.log
```

---

## 📞 Support Resources

- **Documentation**: See README_FRONTEND.md and API_DOCUMENTATION.md
- **Issues**: Check GitHub Issues
- **Logs**: Review app.log and system logs
- **Debug**: Enable Flask debug mode (development only)

---

**Last Updated:** March 4, 2026  
**Version:** 1.0.0

Happy Deploying! 🚀
