from services.text_analyzer import TextAnalyzer
from services.email_checker import EmailChecker
from services.url_checker import URLChecker
from services.urgency_detector import UrgencyDetector


class RiskEngine:
    """
    Main fraud detection engine that combines multiple signals
    to produce comprehensive risk assessment.
    
    Weighting:
    - Text Similarity: 40%
    - Email Analysis: 20%
    - URL Analysis: 20%
    - Urgency Detection: 10%
    - Company Validation: 10%
    """
    
    # Weights for each signal
    WEIGHTS = {
        'text': 0.40,
        'email': 0.20,
        'url': 0.20,
        'urgency': 0.10,
        'company': 0.10
    }
    
    # Risk level thresholds
    RISK_LEVELS = {
        'low': (0, 35),
        'medium': (35, 70),
        'high': (70, 100)
    }
    
    def __init__(self):
        """Initialize all detection services."""
        self.text_analyzer = TextAnalyzer()
        self.email_checker = EmailChecker()
        self.url_checker = URLChecker()
        self.urgency_detector = UrgencyDetector()
    
    def analyze(self, title: str, description: str, email: str, website: str, company_name: str = "") -> dict:
        """
        Comprehensive fraud detection analysis.
        
        Args:
            title: Job title or posting title
            description: Full job description/posting text
            email: Contact email from posting
            website: Company website or posting URL
            company_name: Official company name (optional, for validation)
        
        Returns:
            Dictionary containing:
            {
                'final_risk_score': float (0-100),
                'risk_level': str ('Low', 'Medium', 'High'),
                'signals': {
                    'text': { 'score': float, 'weight': float },
                    'email': { 'score': float, 'weight': float },
                    'url': { 'score': float, 'weight': float },
                    'urgency': { 'score': float, 'weight': float },
                    'company': { 'score': float, 'weight': float }
                }
            }
        """
        
        # Analyze each signal
        text_score = self._analyze_text(title, description)
        email_score = self._analyze_email(email, company_name)
        url_score = self._analyze_url(website)
        urgency_score = self._analyze_urgency(description)
        company_score = self._analyze_company(company_name)
        
        # Combine scores with weights
        final_risk_score = (
            text_score * self.WEIGHTS['text'] +
            email_score * self.WEIGHTS['email'] +
            url_score * self.WEIGHTS['url'] +
            urgency_score * self.WEIGHTS['urgency'] +
            company_score * self.WEIGHTS['company']
        )
        
        # Determine risk level
        risk_level = self._get_risk_level(final_risk_score)
        
        # Build response
        return {
            'final_risk_score': round(final_risk_score, 2),
            'risk_level': risk_level,
            'confidence': round((final_risk_score / 100) * 100, 2),  # Confidence percentage
            'signals': {
                'text': {
                    'score': round(text_score, 2),
                    'weight': self.WEIGHTS['text'],
                    'description': 'Similarity to known scam patterns'
                },
                'email': {
                    'score': round(email_score, 2),
                    'weight': self.WEIGHTS['email'],
                    'description': 'Email address risk assessment'
                },
                'url': {
                    'score': round(url_score, 2),
                    'weight': self.WEIGHTS['url'],
                    'description': 'Website URL and domain reputation'
                },
                'urgency': {
                    'score': round(urgency_score, 2),
                    'weight': self.WEIGHTS['urgency'],
                    'description': 'Pressure and urgency tactics detected'
                },
                'company': {
                    'score': round(company_score, 2),
                    'weight': self.WEIGHTS['company'],
                    'description': 'Company validation and legitimacy'
                }
            }
        }
    
    def _analyze_text(self, title: str, description: str) -> float:
        """Analyze text using sentence embeddings."""
        try:
            combined_text = f"{title} {description}"
            score = self.text_analyzer.analyze(combined_text)
            return float(score)
        except Exception as e:
            print(f"Error in text analysis: {e}")
            return 0.0
    
    def _analyze_email(self, email: str, company_name: str = "") -> float:
        """Analyze email for suspicious patterns."""
        try:
            score = self.email_checker.analyze(email, company_name)
            return float(score)
        except Exception as e:
            print(f"Error in email analysis: {e}")
            return 0.0
    
    def _analyze_url(self, website: str) -> float:
        """Analyze URL for suspicious patterns."""
        try:
            score = self.url_checker.analyze(website)
            return float(score)
        except Exception as e:
            print(f"Error in URL analysis: {e}")
            return 0.0
    
    def _analyze_urgency(self, description: str) -> float:
        """Detect urgency and pressure tactics."""
        try:
            score = self.urgency_detector.analyze(description)
            return float(score)
        except Exception as e:
            print(f"Error in urgency detection: {e}")
            return 0.0
    
    def _analyze_company(self, company_name: str) -> float:
        """
        Validate company legitimacy.
        This is a placeholder for future company validation API integration.
        """
        try:
            # Placeholder: Basic validation
            if not company_name or len(company_name.strip()) == 0:
                return 40.0  # No company name = higher risk
            
            if len(company_name.strip()) < 2:
                return 50.0  # Too short = suspicious
            
            # If company name exists, assume lower risk (0)
            return 0.0
        except Exception as e:
            print(f"Error in company validation: {e}")
            return 20.0
    
    def _get_risk_level(self, score: float) -> str:
        """
        Convert numeric risk score to risk level.
        
        Args:
            score: Risk score (0-100)
        
        Returns:
            Risk level: 'Low', 'Medium', or 'High'
        """
        if score < self.RISK_LEVELS['low'][1]:
            return 'Low'
        elif score < self.RISK_LEVELS['medium'][1]:
            return 'Medium'
        else:
            return 'High'
