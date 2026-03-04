# InternTrust Frontend - Complete Guide

## 📋 Overview

The InternTrust Frontend is a modern, responsive web application that provides students with an easy-to-use interface to:
- ✅ Create an account and login
- ✅ Create and manage their profile
- ✅ Analyze job postings for fraud risk
- ✅ View analysis history
- ✅ Export reports

**Technology Stack:**
- HTML5
- CSS3 (Bootstrap 5)
- JavaScript (Vanilla)
- RESTful API calls

---

## 🎯 Features

### 1. Authentication System
- **Login Page** - Existing users can login with email and password
- **Registration Page** - New users can create accounts
- **Password Recovery** - Forgot password functionality
- **Session Management** - Secure token-based authentication

### 2. Profile Creation & Management
- Student information capture:
  - Name, Email
  - University/College
  - Degree and Year
  - Phone Number
  - Career Interests
- Profile editing capabilities
- Persistent storage of profile data

### 3. Job Analysis Dashboard
- **Quick Check** - Fast analysis on home page
- **Detailed Analysis** - In-depth job posting analysis
- **Real-time Results** - Instant fraud detection scoring
- **Visual Risk Indicators** - Color-coded risk levels

### 4. Analysis History
- Track all previous job analyses
- View historical data with timestamps
- Risk level tracking
- Export history to CSV

### 5. Responsive Design
- Works on desktop, tablet, and mobile
- Touch-friendly interface
- Optimized performance

---

## 📁 File Structure

```
frontend/
├── index.html              # Main application page
├── assets/
│   ├── css/
│   │   └── style.css      # Complete styling
│   └── js/
│       └── app.js         # Application logic
└── README_FRONTEND.md     # This file
```

---

## 🚀 Getting Started

### Prerequisites
- Web browser (Chrome, Firefox, Safari, Edge)
- InternTrust backend running on `http://localhost:5000`
- Internet connection for CDN resources (Bootstrap, Font Awesome)

### Installation

The frontend is served automatically by the Flask backend. No additional setup required!

### Running the Application

1. **Start the backend server:**
   ```bash
   cd InternTrust/backend
   python app.py
   ```

2. **Open the frontend in your browser:**
   ```
   http://localhost:5000
   ```

3. **You will see the login page** - Ready to use!

---

## 📖 Usage Guide

### 1. Creating an Account

```
1. Click "Create Account"
2. Enter your details:
   - First Name
   - Last Name
   - Email Address
   - Password (min 8 chars, uppercase + number)
   - Confirm password
3. Accept Terms & Conditions
4. Click "Create Account"
5. Fill in your profile information
6. Start analyzing job postings!
```

### 2. Analyzing a Job Posting

**Method 1: Quick Check (Home Page)**
```
1. Go to Home page
2. Fill in the form:
   - Job Title
   - Job Description (paste full description)
   - Contact Email
   - Company Website
   - Company Name (optional)
3. Click "Analyze Now"
4. View instant results
```

**Method 2: Detailed Analysis**
```
1. Click "Check Now" in navigation
2. Fill in all required fields
3. Click "Analyze"
4. Get comprehensive risk report
```

### 3. Understanding Results

**Risk Levels:**
- **Low (0-35)** ✅ 
  - Safe to proceed
  - No significant fraud indicators
  - Send your application

- **Medium (35-70)** ⚠️ 
  - Verify before proceeding
  - Contact company directly
  - Be cautious with personal info

- **High (70-100)** ❌ 
  - Likely fraudulent
  - Avoid applying
  - Do not share personal information

**Signal Breakdown:**
- **Text Analysis** (40%) - Job description similarity to scam patterns
- **Email Check** (20%) - Email validity and disposable domain detection
- **URL Check** (20%) - Website legitimacy and reachability
- **Urgency Detection** (10%) - High-pressure tactic phrases
- **Company Validation** (10%) - Company legitimacy

### 4. Viewing History

```
1. Click "History" in navigation
2. See all previous analyses
3. Click eye icon to view details
4. Click "Export" to download CSV
```

### 5. Managing Profile

```
1. Click "Profile" in navigation
2. View/Edit your information
3. Update interests
4. Save changes
```

---

## 🔐 Security Features

✅ **Local Storage** - User data stored locally in browser
✅ **No Password Storage** - Passwords validated in memory only
✅ **CORS Protection** - Backend validates all requests
✅ **Input Validation** - All inputs validated before sending
✅ **XSS Prevention** - HTML properly escaped
✅ **Error Handling** - Safe error messages

**Note:** This is a demo application. For production:
- Use proper backend authentication (JWT/OAuth)
- Implement HTTPS/TLS
- Add database for persistent storage
- Use secure password hashing
- Implement rate limiting

---

## 🎨 Customization

### Changing Colors

Edit `frontend/assets/css/style.css`:

```css
:root {
    --primary-color: #007bff;      /* Change primary blue */
    --danger-color: #dc3545;       /* Change danger red */
    --success-color: #28a745;      /* Change success green */
    --warning-color: #ffc107;      /* Change warning yellow */
    --info-color: #17a2b8;         /* Change info cyan */
}
```

### Changing Logos & Branding

Find in `frontend/index.html`:
- `InternTrust` text - Replace with your app name
- Colors in inline styles
- Navigation links

### Modifying API Endpoint

In `frontend/assets/js/app.js`:

```javascript
const API_URL = 'http://localhost:5000';  // Change this URL
```

---

## 🐛 Troubleshooting

### Issue: "Cannot connect to backend"

**Solution:**
1. Ensure Flask backend is running: `python backend/app.py`
2. Check port 5000 is not in use: `netstat -ano | findstr :5000`
3. Check browser console for exact error (F12)
4. Try `http://localhost:5000` directly

### Issue: Styles not loading

**Solution:**
1. Hard refresh page: `Ctrl+Shift+R` (Windows) or `Cmd+Shift+R` (Mac)
2. Clear browser cache
3. Check network tab in DevTools (F12) for CSS loading errors

### Issue: Data not persisting

**Solution:**
1. Check browser allows localStorage (Settings > Privacy)
2. Clear browser cache and cookies
3. Try different browser
4. Check console for JavaScript errors (F12)

### Issue: Form not submitting

**Solution:**
1. Fill all required fields (marked with *)
2. Check for validation messages
3. Open console (F12) for JavaScript errors
4. Ensure backend is accessible

### Issue: Analysis takes too long

**Solution:**
1. Model loading on first request takes (3-5 minutes)
2. Subsequent requests should be 100-200ms
3. Check network connectivity
4. Close other heavy applications

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+L` | Quick focus on email input |
| `F12` | Open Developer Tools |
| `Ctrl+Shift+R` | Hard refresh page |
| `Escape` | Close alert messages (when focused) |

---

## 📊 Browser Compatibility

| Browser | Version | Status |
|---------|---------|--------|
| Chrome | 90+ | ✅ Full Support |
| Firefox | 88+ | ✅ Full Support |
| Safari | 14+ | ✅ Full Support |
| Edge | 90+ | ✅ Full Support |
| IE | Any | ❌ Not Supported |

---

## 🔄 Data Flow

```
User Input (Form)
    ↓
JavaScript Validation
    ↓
API Request to Backend
    ↓
Backend Analysis (Risk Engine)
    ↓
JSON Response
    ↓
Display Results
    ↓
Save to Local Storage (History)
```

---

## 🧪 Testing Manually

### Test Case 1: Safe Job
```
Title: Senior Software Engineer
Description: Join our engineering team at XYZ Corp. 
Email: careers@xyzcorp.com
Website: https://xyzcorp.com
Company: XYZ Corporation

Expected Result: Low Risk (✅)
```

### Test Case 2: Obvious Scam
```
Title: MAKE $5000 A WEEK!!!
Description: Limited seats! Pay $99 registration fee. 
Immediate joining required!
Email: noreply@tempmail.com
Website: https://scam.xyz
Company: (leave empty)

Expected Result: High Risk (❌)
```

### Test Case 3: Suspicious Job
```
Title: Work From Home Data Entry
Description: Easy work part-time. 
Limited positions. Apply immediately!
Email: recruiter@smallbiz.tk
Website: https://easy-money.click
Company: SmallBiz Inc

Expected Result: Medium Risk (⚠️)
```

---

## 🚀 Deployment

### Option 1: Flask Built-in Server (Development)
```bash
cd backend
python app.py
# Access at http://localhost:5000
```

### Option 2: Production with Gunicorn

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Option 3: Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.10
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "backend/app.py"]
```

Build and run:
```bash
docker build -t interntrust .
docker run -p 5000:5000 interntrust
```

### Option 4: Cloud Deployment (Heroku)

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name
git push heroku main
```

---

## 📈 Performance Tips

1. **First Load**: Model loads on first analysis (~3-5 min)
2. **Caching**: Use browser caching for static assets
3. **Compression**: Enable gzip on server
4. **Lazy Loading**: Images load on demand
5. **CDN**: Use CDN for Bootstrap and Font Awesome

---

## 🔊 Accessibility

✅ Semantic HTML
✅ ARIA labels for screen readers
✅ Color contrast ratios meet WCAG AA
✅ Keyboard navigation support
✅ Form labels and placeholders

---

## 📱 Mobile Optimization

- Responsive Bootstrap grid
- Touch-friendly buttons (min 44x44px)
- Vertical layout on small screens
- Optimized fonts for readability
- Reduced animations on mobile

---

## 🔗 API Reference

### Analyze Endpoint
```
POST /analyze

Request:
{
  "title": "Job Title",
  "description": "Description",
  "email": "contact@email.com",
  "website": "https://company.com",
  "company_name": "Company Name" (optional)
}

Response:
{
  "success": true,
  "data": {
    "final_risk_score": 45.5,
    "risk_level": "Medium",
    "confidence": 45.5,
    "signals": {
      "text": {"score": X, "weight": 0.4},
      "email": {"score": X, "weight": 0.2},
      "url": {"score": X, "weight": 0.2},
      "urgency": {"score": X, "weight": 0.1},
      "company": {"score": X, "weight": 0.1}
    }
  }
}
```

---

## 🎓 Learning Resources

- **Bootstrap 5**: https://getbootstrap.com/docs/5.0
- **Font Awesome**: https://fontawesome.com/icons
- **Fetch API**: https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API
- **Local Storage**: https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage

---

## 🤝 Contributing

To improve the frontend:

1. Test in multiple browsers
2. Test on mobile devices
3. Check accessibility with screen reader
4. Validate CSS/HTML
5. Test with slow network (DevTools)

---

## 📝 License

Proprietary - InternTrust Team

---

## 🆘 Support

For issues or questions:

1. Check this README
2. Review Troubleshooting section
3. Check browser console (F12)
4. Check backend logs
5. Review backend API_DOCUMENTATION.md

---

## 🎉 Features Coming Soon

- [ ] Email verification
- [ ] Two-factor authentication
- [ ] Saved notes on analyses
- [ ] AI chatbot support
- [ ] Mobile app (React Native)
- [ ] Dark mode
- [ ] Multi-language support
- [ ] Advanced reporting

---

**Version:** 1.0.0  
**Last Updated:** March 4, 2026  
**Status:** Production Ready

Happy Analyzing! 🛡️
