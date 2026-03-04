"""
Example usage and testing script for InternTrust API.
This script demonstrates how to use the fraud detection API.
"""

import requests
import json
import time
from typing import Dict, List


class InternTrustClient:
    """Client for interacting with InternTrust API."""
    
    def __init__(self, base_url: str = "http://localhost:5000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def analyze(self, title: str, description: str, email: str, 
                website: str, company_name: str = "") -> Dict:
        """
        Analyze a job posting for fraud indicators.
        
        Args:
            title: Job title
            description: Job description
            email: Contact email
            website: Company website
            company_name: Company name (optional)
        
        Returns:
            Analysis result dictionary
        """
        payload = {
            "title": title,
            "description": description,
            "email": email,
            "website": website,
            "company_name": company_name
        }
        
        try:
            response = self.session.post(
                f"{self.base_url}/analyze",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                return {
                    "success": False,
                    "error": f"HTTP {response.status_code}: {response.text}"
                }
        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "error": f"Could not connect to {self.base_url}. Is the server running?"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    def health_check(self) -> bool:
        """Check if API is running."""
        try:
            response = self.session.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def batch_analyze(self, jobs: List[Dict], delay: float = 0.5) -> List[Dict]:
        """
        Analyze multiple jobs with rate limiting.
        
        Args:
            jobs: List of job dictionaries
            delay: Delay between requests in seconds
        
        Returns:
            List of analysis results
        """
        results = []
        for i, job in enumerate(jobs, 1):
            print(f"Analyzing job {i}/{len(jobs)}... ", end="", flush=True)
            result = self.analyze(**job)
            results.append(result)
            print(f"Risk: {result.get('data', {}).get('risk_level', 'Error')}")
            
            if i < len(jobs):
                time.sleep(delay)
        
        return results


def format_result(result: Dict) -> str:
    """Format analysis result for display."""
    if not result.get('success'):
        return f"❌ Error: {result.get('error', 'Unknown error')}"
    
    data = result.get('data', {})
    score = data.get('final_risk_score', 0)
    level = data.get('risk_level', 'Unknown')
    
    # Color coding for risk levels
    risk_emoji = {
        'Low': '✅',
        'Medium': '⚠️',
        'High': '❌'
    }
    
    signals = data.get('signals', {})
    signal_str = "\n  Signals:"
    for signal_name, signal_data in signals.items():
        signal_str += f"\n    {signal_name.upper()}: {signal_data.get('score', 0):.1f} (weight: {signal_data.get('weight', 0):.0%})"
    
    return f"""{risk_emoji.get(level, '❓')} {level} Risk (Score: {score:.1f}/100)
{signal_str}"""


# Test cases
TEST_JOBS = [
    {
        "name": "Legitimate Job",
        "job": {
            "title": "Senior Software Engineer",
            "description": "We are seeking an experienced software engineer to join our platform team. You'll work on scalable systems serving millions of users. Requirements: 5+ years experience in Python/Java, strong CS fundamentals, experience with microservices. Competitive salary and benefits. Apply at careers@company.com",
            "email": "careers@company.com",
            "website": "https://company.com",
            "company_name": "Tech Corp"
        }
    },
    {
        "name": "Obvious Scam",
        "job": {
            "title": "MAKE $5000 A WEEK FROM HOME!!!",
            "description": "Limited seats available! Immediate joining required! Pay only $99 registration fee to get started. Work from home and earn huge money instantly! No interview needed. Guaranteed job offer. Seniors aged 55+ also welcome. Start today!",
            "email": "noreply@tempmail.com",
            "website": "https://get-rich-quick.xyz",
            "company_name": ""
        }
    },
    {
        "name": "Moderate Risk",
        "job": {
            "title": "Work From Home Data Entry",
            "description": "Easy data entry job! Limited positions available. Work from home part-time or full-time. Simple tasks. Flexible hours. Only 10 seats left! Apply immediately to secure your spot. High pay for minimal work.",
            "email": "recruiter@smallbiz.tk",
            "website": "https://easy-work.click",
            "company_name": "SmallBiz Inc"
        }
    },
    {
        "name": "Questionable Email",
        "job": {
            "title": "Marketing Specialist",
            "description": "Join our dynamic marketing team and help grow our brand. Work on exciting campaigns and projects with creative professionals. Competitive compensation package.",
            "email": "akjsdhaksjd123456@tempmail.com",
            "website": "https://legitimate-company.com",
            "company_name": ""
        }
    }
]


def main():
    """Run example tests."""
    print("="*70)
    print("InternTrust Fraud Detection - Example Usage")
    print("="*70)
    
    # Initialize client
    client = InternTrustClient()
    
    # Check health
    print("\n🔍 Checking server health...")
    if client.health_check():
        print("✅ Server is running and healthy!")
    else:
        print("❌ Could not connect to server. Make sure it's running:")
        print("   python backend/app.py")
        return
    
    # Run tests
    print("\n" + "="*70)
    print("Running Test Cases")
    print("="*70)
    
    for test in TEST_JOBS:
        print(f"\n📋 Test: {test['name']}")
        print("-" * 70)
        
        result = client.analyze(**test['job'])
        print(format_result(result))
        
        # Show request data
        if False:  # Set to True for debugging
            print(f"\nRequest: {json.dumps(test['job'], indent=2)}")
            print(f"\nResponse: {json.dumps(result, indent=2)}")
    
    # Batch analysis example
    print("\n" + "="*70)
    print("Batch Analysis Example")
    print("="*70)
    
    batch_jobs = [test['job'] for test in TEST_JOBS]
    print(f"\n📦 Analyzing {len(batch_jobs)} jobs...")
    results = client.batch_analyze(batch_jobs)
    
    # Summary
    print("\n" + "="*70)
    print("Summary")
    print("="*70)
    
    low = sum(1 for r in results if r.get('data', {}).get('risk_level') == 'Low')
    medium = sum(1 for r in results if r.get('data', {}).get('risk_level') == 'Medium')
    high = sum(1 for r in results if r.get('data', {}).get('risk_level') == 'High')
    errors = sum(1 for r in results if not r.get('success'))
    
    print(f"""
Results Summary:
  ✅ Low Risk: {low}
  ⚠️  Medium Risk: {medium}
  ❌ High Risk: {high}
  🚫 Errors: {errors}
  📊 Total: {len(results)}
""")


if __name__ == "__main__":
    main()
