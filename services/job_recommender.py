"""
Job recommendation service that loads real job postings from a CSV dataset.
Maps industry/function to student interests and filters by fraudulent status.
"""
from typing import List, Dict
import pandas as pd
from pathlib import Path

# Load the job dataset
DATA_DIR = Path(__file__).parent.parent / 'data'
CSV_FILE = DATA_DIR / 'Fake_Real_Job_Posting.csv'


def _map_industry_to_interest(industry: str, function: str) -> str:
    """Map industry and function columns to interest categories.
    
    Returns one of: 'tech', 'business', 'marketing', 'finance', or None.
    """
    industry = str(industry or "").lower()
    function = str(function or "").lower()
    
    # Tech-related industries
    if any(x in industry for x in ['information technology', 'internet', 'computer software', 
                                     'software', 'engineering', 'technology']):
        return 'tech'
    
    # Marketing
    if any(x in function for x in ['marketing', 'sales']) or 'marketing' in industry:
        return 'marketing'
    
    # Finance
    if any(x in function for x in ['finance', 'accounting']) or 'financial' in industry:
        return 'finance'
    
    # Business (default catch-all for business roles)
    if any(x in function for x in ['business', 'management', 'operations', 'strategy']):
        return 'business'
    
    return None


def _load_jobs() -> List[Dict]:
    """Load and process jobs from CSV file."""
    if not CSV_FILE.exists():
        return []
    
    try:
        df = pd.read_csv(CSV_FILE, index_col=0)
        jobs = []
        
        for idx, row in df.iterrows():
            # Only include real jobs (fraudulent == 'Real')
            if str(row.get('fraudulent', '')).strip() != 'Real':
                continue
            
            title = str(row.get('title', ''))
            industry = str(row.get('industry', ''))
            function = str(row.get('function', ''))
            
            # Map to interest category
            category = _map_industry_to_interest(industry, function)
            if not category:
                continue
            
            # Create job entry
            job = {
                "title": title,
                "link": f"https://jobs.example.com/{idx}",  # Placeholder link
                "category": category,
                "risk_level": "low",  # All from dataset are real (low risk)
                "industry": industry,
                "location": str(row.get('location', 'Not specified')),
            }
            jobs.append(job)
        
        return jobs
    except Exception as e:
        print(f"Error loading jobs from CSV: {e}")
        return []


# Load jobs once on module import
JOBS = _load_jobs()


def get_safe_jobs(interests: List[str]) -> List[Dict]:
    """Return jobs matching one of the provided interests.
    
    Args:
        interests: List of interest categories (e.g., ['tech', 'marketing'])
    
    Returns:
        List of dicts with title, link, category, risk_level, industry, location
    """
    if not interests:
        return []
    
    # Normalize interests to lowercase strings
    normalized = {str(i).lower() for i in interests}
    
    # Filter jobs by matching interests
    results = [job for job in JOBS if job["category"] in normalized]
    
    return results
