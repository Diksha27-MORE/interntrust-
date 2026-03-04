/**
 * InternTrust Frontend - JavaScript Application
 * Handles authentication, data management, and backend communication
 */

// Configuration
// Use relative URL so frontend will work regardless of host/port.
const API_URL = '';
// timeout variable left for reference; fetch doesn't support timeout directly.
const BACKEND_TIMEOUT = 30000; // (unused)

// Application State
let appState = {
    isLoggedIn: false,
    currentUser: null,
    userProfile: null,
    analysisHistory: [],
    currentAnalysis: null
};

// ============================================
// INITIALIZATION & PAGE MANAGEMENT
// ============================================

document.addEventListener('DOMContentLoaded', function () {
    console.log('InternTrust Frontend Initialized');
    initializeApp();
    setupEventListeners();
    loadFromLocalStorage();
});

function initializeApp() {
    // Check if user is logged in
    if (localStorage.getItem('userToken')) {
        appState.isLoggedIn = true;
        appState.currentUser = JSON.parse(localStorage.getItem('userProfile'));
        loadUserProfile();
        showPage('home');
        updateNavbarForLoggedIn();
    } else {
        showPage('login');
    }
}

function updateNavbarForLoggedIn() {
    const navMenu = document.getElementById('navMenu');
    if (appState.isLoggedIn) {
        navMenu.style.display = 'flex';
    }
}

function showPage(pageName) {
    // Hide all pages
    const pages = document.querySelectorAll('.page-content');
    pages.forEach(page => page.classList.add('d-none'));

    // Show selected page
    const selectedPage = document.getElementById(pageName + '-page');
    if (selectedPage) {
        selectedPage.classList.remove('d-none');
    }

    // Update page-specific content
    if (pageName === 'home') {
        updateDashboard();
    } else if (pageName === 'history') {
        displayHistory();
    } else if (pageName === 'profile') {
        loadProfileForm();
    }
}

// ============================================
// EVENT LISTENERS
// ============================================

function setupEventListeners() {
    // Login Form
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }

    // Register Form
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', handleRegister);
    }

    // Forgot Password Form
    const forgotPasswordForm = document.getElementById('forgotPasswordForm');
    if (forgotPasswordForm) {
        forgotPasswordForm.addEventListener('submit', handleForgotPassword);
    }

    // Profile Form
    const profileForm = document.getElementById('profileForm');
    if (profileForm) {
        profileForm.addEventListener('submit', handleProfileSubmit);
    }

    // Quick Check Form (Home)
    const quickCheckForm = document.getElementById('quickCheckForm');
    if (quickCheckForm) {
        quickCheckForm.addEventListener('submit', handleQuickAnalysis);
    }

    // Analyze Form
    const analyzeForm = document.getElementById('analyzeForm');
    if (analyzeForm) {
        analyzeForm.addEventListener('submit', handleAnalyzeSubmit);
    }
}

// ============================================
// AUTHENTICATION
// ============================================

function handleLogin(e) {
    e.preventDefault();

    const email = document.getElementById('loginEmail').value;
    const password = document.getElementById('loginPassword').value;

    // Validate inputs
    if (!email || !password) {
        showAlert('Please fill in all fields', 'danger');
        return;
    }

    // Mock authentication (Replace with real API call)
    if (validatePassword(password)) {
        // Simulate successful login
        appState.isLoggedIn = true;
        appState.currentUser = {
            email: email,
            name: email.split('@')[0]
        };

        // Save to localStorage
        localStorage.setItem('userToken', 'mock_token_' + Date.now());
        localStorage.setItem('userProfile', JSON.stringify(appState.currentUser));

        showAlert('Login successful! Redirecting...', 'success');

        setTimeout(() => {
            updateNavbarForLoggedIn();
            showPage('profile');
            document.getElementById('profileEmail').value = email;
        }, 500);
    } else {
        showAlert('Invalid email or password', 'danger');
    }
}

function handleRegister(e) {
    e.preventDefault();

    const firstName = document.getElementById('firstName').value;
    const lastName = document.getElementById('lastName').value;
    const email = document.getElementById('registerEmail').value;
    const password = document.getElementById('registerPassword').value;
    const confirmPassword = document.getElementById('confirmPassword').value;

    // Validation
    if (!firstName || !lastName || !email || !password || !confirmPassword) {
        showAlert('Please fill in all fields', 'danger');
        return;
    }

    if (password !== confirmPassword) {
        showAlert('Passwords do not match', 'danger');
        return;
    }

    if (!validatePasswordStrength(password)) {
        showAlert('Password must be at least 8 characters with uppercase and numbers', 'danger');
        return;
    }

    // Simulate successful registration
    appState.currentUser = {
        email: email,
        name: firstName + ' ' + lastName
    };

    appState.isLoggedIn = true;

    // Save to localStorage
    localStorage.setItem('userToken', 'mock_token_' + Date.now());
    localStorage.setItem('userProfile', JSON.stringify(appState.currentUser));

    showAlert('Account created successfully! Setting up profile...', 'success');

    setTimeout(() => {
        updateNavbarForLoggedIn();
        switchToLogin();
        showPage('profile');
        document.getElementById('profileEmail').value = email;
    }, 1000);
}

function handleForgotPassword(e) {
    e.preventDefault();

    const email = document.getElementById('resetEmail').value;

    if (!email) {
        showAlert('Please enter your email', 'danger');
        return;
    }

    // Simulate password reset
    showAlert('Password reset link has been sent to ' + email, 'success');

    setTimeout(() => {
        switchToLogin();
    }, 1500);
}

function validatePassword(password) {
    return password && password.length >= 6; // Simple validation for demo
}

function validatePasswordStrength(password) {
    const hasUpperCase = /[A-Z]/.test(password);
    const hasNumber = /[0-9]/.test(password);
    const isLongEnough = password.length >= 8;

    return hasUpperCase && hasNumber && isLongEnough;
}

// ============================================
// PROFILE MANAGEMENT
// ============================================

function loadProfileForm() {
    if (appState.currentUser) {
        document.getElementById('profileEmail').value = appState.currentUser.email;
        document.getElementById('profileName').value = appState.currentUser.name || '';
    }
}

function handleProfileSubmit(e) {
    e.preventDefault();

    const profile = {
        name: document.getElementById('profileName').value,
        email: document.getElementById('profileEmail').value,
        university: document.getElementById('profileUniversity').value,
        degree: document.getElementById('profileDegree').value,
        year: document.getElementById('profileYear').value,
        phone: document.getElementById('profilePhone').value,
        interests: getSelectedInterests()
    };

    // Validation
    if (!profile.name || !profile.university || !profile.degree || !profile.year || !profile.phone) {
        showAlert('Please fill in all required fields', 'danger');
        return;
    }

    // Save profile
    appState.userProfile = profile;
    localStorage.setItem('userProfile', JSON.stringify({
        ...appState.currentUser,
        profile: profile
    }));

    showAlert('Profile created successfully!', 'success');

    setTimeout(() => {
        showPage('home');
        // after creating profile fetch recommendations
        fetchRecommendations();
    }, 1000);
}

function getSelectedInterests() {
    const interests = [];
    for (let i = 1; i <= 4; i++) {
        const checkbox = document.getElementById('interest' + i);
        if (checkbox && checkbox.checked) {
            interests.push(checkbox.value);
        }
    }
    return interests;
}

function loadUserProfile() {
    const stored = localStorage.getItem('userProfile');
    if (stored) {
        const data = JSON.parse(stored);
        appState.currentUser = data;
        appState.userProfile = data.profile || null;
        updateUserGreeting();
        // fetch recommendations whenever we load a profile
        fetchRecommendations();
    }
}

function updateUserGreeting() {
    const greeting = document.getElementById('userGreeting');
    if (greeting && appState.currentUser) {
        const name = appState.currentUser.name || appState.currentUser.email.split('@')[0];
        greeting.textContent = name.split(' ')[0]; // First name only
    }
}

// ============================================
// ANALYSIS & BACKEND COMMUNICATION
// ============================================

// ============================================
// RECOMMENDATION LOGIC
// ============================================

async function fetchRecommendations() {
    if (!appState.userProfile || !appState.userProfile.interests) {
        return;
    }

    try {
        const response = await fetch(`${API_URL}/api/recommend`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ interests: appState.userProfile.interests })
        });

        if (!response.ok) {
            throw new Error('Failed to fetch recommendations');
        }

        const result = await response.json();
        if (result.success) {
            appState.recommendations = result.jobs;
            displayRecommendations();
        }
    } catch (error) {
        console.error('Recommendation error:', error);
    }
}

function displayRecommendations() {
    const section = document.getElementById('recommendations-section');
    const content = document.getElementById('recommendations-content');

    if (appState.recommendations && appState.recommendations.length) {
        section.classList.remove('d-none');
        content.innerHTML = appState.recommendations.map(job =>
            `<div class="mb-2"><a href="${job.link}" target="_blank">${job.title}</a> <small class="text-muted">(${job.category})</small></div>`
        ).join('');
    } else {
        section.classList.add('d-none');
    }
}

// ============================================
// ANALYSIS & BACKEND COMMUNICATION
// ============================================

async function handleQuickAnalysis(e) {
    e.preventDefault();

    const data = {
        title: document.getElementById('quickTitle').value,
        description: document.getElementById('quickDesc').value,
        email: document.getElementById('quickEmail').value,
        website: document.getElementById('quickWebsite').value,
        company_name: document.getElementById('quickCompany').value
    };

    await performAnalysis(data, 'resultSection', 'resultContent', 'resultHeader');
}

async function handleAnalyzeSubmit(e) {
    e.preventDefault();

    const data = {
        title: document.getElementById('analyzeTitle').value,
        description: document.getElementById('analyzeDesc').value,
        email: document.getElementById('analyzeEmail').value,
        website: document.getElementById('analyzeWebsite').value,
        company_name: document.getElementById('analyzeCompany').value
    };

    await performAnalysis(data, 'analyzeResultSection', 'analyzeResultContent', 'analyzeResultHeader');
}

async function performAnalysis(data, resultSectionId, resultContentId, resultHeaderId) {
    const resultSection = document.getElementById(resultSectionId);
    const resultContent = document.getElementById(resultContentId);

    // Show loading
    resultSection.classList.remove('d-none');
    resultContent.innerHTML = `
        <div class="spinner-container">
            <div class="spinner"></div>
            <p class="ms-3">Analyzing job posting...</p>
        </div>
    `;

    try {
        // Call backend API
        const response = await fetch(`${API_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data),
            timeout: BACKEND_TIMEOUT
        });

        if (!response.ok) {
            throw new Error('API request failed');
        }

        const result = await response.json();

        if (result.success && result.data) {
            displayAnalysisResult(result.data, resultContent, resultHeaderId);
            saveToHistory(data, result.data);
        } else {
            showAlert('Error analyzing job posting: ' + (result.error || 'Unknown error'), 'danger');
        }
    } catch (error) {
        console.error('Analysis error:', error);
        resultContent.innerHTML = `
            <div class="alert alert-danger">
                <i class="fas fa-exclamation-circle"></i> 
                Unable to connect to backend. Make sure the server is running on port 5000.
                <br><small>Error: ${error.message}</small>
            </div>
        `;
    }
}

function displayAnalysisResult(data, resultContent, resultHeaderId) {
    const score = data.final_risk_score;
    const level = data.risk_level.toLowerCase();
    const signals = data.signals;

    let riskBadgeClass = level === 'low' ? 'low' : (level === 'high' ? 'high' : 'medium');
    let riskIcon = level === 'low' ? '✓' : (level === 'high' ? '⚠' : '!');

    let html = `
        <div class="result-badge ${riskBadgeClass}">
            ${riskIcon} Risk Level: ${data.risk_level.toUpperCase()}
        </div>

        <div class="risk-score-circle ${level}">
            ${score.toFixed(1)}
            <small style="font-size: 0.4em; margin-top: 5px;">/ 100</small>
        </div>

        <h5 class="text-center mb-4">
            Confidence: ${data.confidence.toFixed(1)}%
        </h5>

        <div class="alert alert-info mb-4">
            <i class="fas fa-info-circle"></i> 
            <strong>What does this mean?</strong>
            <br>
            ${getRiskExplanation(data.risk_level)}
        </div>

        <h6 class="fw-bold mb-3">Detailed Signal Analysis</h6>
        <div class="signals-container">
            ${displaySignals(signals)}
        </div>

        <div class="mt-4 text-center">
            <button class="btn btn-success" onclick="showPage('history')">
                <i class="fas fa-history"></i> View All History
            </button>
        </div>
    `;

    resultContent.innerHTML = html;

    // Update header color based on risk level
    const resultHeader = document.getElementById(resultHeaderId);
    if (level === 'low') {
        resultHeader.className = 'card-header bg-success text-white';
    } else if (level === 'high') {
        resultHeader.className = 'card-header bg-danger text-white';
    } else {
        resultHeader.className = 'card-header bg-warning text-dark';
    }
}

function displaySignals(signals) {
    let html = '';

    for (const [key, signal] of Object.entries(signals)) {
        const borderColor = signal.score > 60 ? '#dc3545' : (signal.score > 35 ? '#ffc107' : '#28a745');

        html += `
            <div class="signal-item" style="border-left-color: ${borderColor};">
                <h6 style="color: ${borderColor};">
                    <i class="fas fa-circle" style="font-size: 0.5em;"></i>
                    ${key.replace(/_/g, ' ').toUpperCase()}
                </h6>
                <div class="signal-score">${signal.score.toFixed(1)}</div>
                <div class="signal-weight">Weight: ${(signal.weight * 100).toFixed(0)}%</div>
                <small class="text-muted">${signal.description}</small>
            </div>
        `;
    }

    return html;
}

function getRiskExplanation(riskLevel) {
    const explanations = {
        'Low': 'This job posting appears to be legitimate. The posting does not show significant fraud indicators. You can proceed with your application.',
        'Medium': 'This job posting has some warning signs. Verify the company details before sharing personal information. Contact the company directly to confirm the job listing.',
        'High': 'This posting shows strong indicators of being fraudulent or a scam. We strongly recommend NOT applying or engaging with this posting. Be cautious with your personal information.'
    };

    return explanations[riskLevel] || 'Unable to determine risk level.';
}

// ============================================
// HISTORY MANAGEMENT
// ============================================

function saveToHistory(jobData, analysisResult) {
    const historyItem = {
        id: Date.now(),
        timestamp: new Date().toLocaleString(),
        title: jobData.title,
        email: jobData.email,
        website: jobData.website,
        riskScore: analysisResult.final_risk_score,
        riskLevel: analysisResult.risk_level,
        data: jobData,
        analysis: analysisResult
    };

    appState.analysisHistory.unshift(historyItem); // Add to beginning
    saveHistoryToStorage();
    updateDashboard();
}

function saveHistoryToStorage() {
    localStorage.setItem('analysisHistory', JSON.stringify(appState.analysisHistory));
}

function loadFromLocalStorage() {
    const storedHistory = localStorage.getItem('analysisHistory');
    if (storedHistory) {
        appState.analysisHistory = JSON.parse(storedHistory);
    }
}

function displayHistory() {
    const historyContent = document.getElementById('historyContent');

    if (appState.analysisHistory.length === 0) {
        historyContent.innerHTML = `
            <div class="alert alert-info">
                <i class="fas fa-info-circle"></i> No analysis history yet. Start checking job postings!
            </div>
        `;
        return;
    }

    let html = `
        <div class="table-responsive">
            <table class="history-table">
                <thead>
                    <tr>
                        <th>Date & Time</th>
                        <th>Job Title</th>
                        <th>Email</th>
                        <th>Risk Level</th>
                        <th>Score</th>
                        <th>Action</th>
                    </tr>
                </thead>
                <tbody>
    `;

    appState.analysisHistory.forEach(item => {
        const riskClass = item.riskLevel.toLowerCase();
        html += `
            <tr>
                <td>${item.timestamp}</td>
                <td><strong>${item.title}</strong></td>
                <td><small>${item.email}</small></td>
                <td>
                    <span class="risk-badge ${riskClass}">
                        ${item.riskLevel.toUpperCase()}
                    </span>
                </td>
                <td><strong>${item.riskScore.toFixed(1)}</strong></td>
                <td>
                    <button class="btn btn-sm btn-outline-primary" onclick="viewHistoryDetail(${item.id})">
                        <i class="fas fa-eye"></i>
                    </button>
                </td>
            </tr>
        `;
    });

    html += `
                </tbody>
            </table>
        </div>
    `;

    historyContent.innerHTML = html;
}

function viewHistoryDetail(id) {
    const item = appState.analysisHistory.find(h => h.id === id);
    if (item) {
        // Display detail in a modal or result section
        showAlert(`Job: ${item.title} - Risk Level: ${item.riskLevel} (${item.riskScore.toFixed(1)}/100)`, 'info');
    }
}

function exportHistory() {
    if (appState.analysisHistory.length === 0) {
        showAlert('No history to export', 'warning');
        return;
    }

    const csv = [
        ['Date', 'Job Title', 'Email', 'Website', 'Risk Level', 'Risk Score'],
        ...appState.analysisHistory.map(item => [
            item.timestamp,
            item.title,
            item.email,
            item.website,
            item.riskLevel,
            item.riskScore.toFixed(2)
        ])
    ].map(row => row.join(',')).join('\n');

    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'interntrust_history_' + new Date().toISOString().split('T')[0] + '.csv';
    a.click();
}

// ============================================
// DASHBOARD
// ============================================

function updateDashboard() {
    updateUserGreeting();
    updateStatistics();
}

function updateStatistics() {
    const total = appState.analysisHistory.length;
    const low = appState.analysisHistory.filter(h => h.riskLevel === 'Low').length;
    const high = appState.analysisHistory.filter(h => h.riskLevel === 'High').length;
    const safe = low; // Safe jobs are low risk

    document.getElementById('statChecked').textContent = total;
    document.getElementById('statScams').textContent = high;
    document.getElementById('statSafe').textContent = safe;
}

// ============================================
// PAGE NAVIGATION
// ============================================

function switchToRegister() {
    document.getElementById('login-page').classList.add('d-none');
    document.getElementById('register-page').classList.remove('d-none');
}

function switchToLogin() {
    document.getElementById('register-page').classList.add('d-none');
    document.getElementById('forgot-password-page').classList.add('d-none');
    document.getElementById('login-page').classList.remove('d-none');
    document.getElementById('loginForm').reset();
}

function switchToForgotPassword() {
    document.getElementById('login-page').classList.add('d-none');
    document.getElementById('forgot-password-page').classList.remove('d-none');
}

function logout() {
    if (confirm('Are you sure you want to logout?')) {
        localStorage.removeItem('userToken');
        localStorage.removeItem('userProfile');
        appState.isLoggedIn = false;
        appState.currentUser = null;
        showAlert('Logged out successfully', 'success');
        setTimeout(() => {
            location.reload();
        }, 800);
    }
}

// ============================================
// UTILITY FUNCTIONS
// ============================================

function showAlert(message, type = 'info') {
    const alertHTML = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            <i class="fas fa-${getAlertIcon(type)}"></i> ${message}
            <button type="button" class="btn-close" onclick="this.parentElement.remove()"></button>
        </div>
    `;

    const alertContainer = document.createElement('div');
    alertContainer.className = 'fixed-top';
    alertContainer.style.cssText = 'top: 80px; left: 20px; right: 20px; width: auto; max-width: 500px; z-index: 9999;';
    alertContainer.innerHTML = alertHTML;

    document.body.appendChild(alertContainer);

    // Auto dismiss after 5 seconds
    setTimeout(() => {
        alertContainer.remove();
    }, 5000);
}

function getAlertIcon(type) {
    const icons = {
        'info': 'info-circle',
        'success': 'check-circle',
        'danger': 'exclamation-circle',
        'warning': 'exclamation-triangle'
    };
    return icons[type] || 'info-circle';
}

// ============================================
// INITIALIZATION ON PAGE LOAD
// ============================================

window.addEventListener('beforeunload', function () {
    saveHistoryToStorage();
});

console.log('InternTrust Application Ready');
