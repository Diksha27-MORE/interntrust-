"""
Input validation utilities for InternTrust backend.
Provides functions to validate various inputs.
"""

import re
from typing import Tuple


def validate_email(email: str) -> Tuple[bool, str]:
    """
    Validate email format.
    
    Args:
        email: Email address to validate
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not email or not isinstance(email, str):
        return False, "Email must be a non-empty string"
    
    email = email.strip()
    
    # Basic email regex
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    if not re.match(email_pattern, email):
        return False, "Invalid email format"
    
    if len(email) > 254:
        return False, "Email too long (max 254 characters)"
    
    return True, ""


def validate_url(url: str) -> Tuple[bool, str]:
    """
    Validate URL format.
    
    Args:
        url: URL to validate
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not url or not isinstance(url, str):
        return False, "URL must be a non-empty string"
    
    url = url.strip()
    
    # Basic URL regex
    url_pattern = r'^https?://[a-zA-Z0-9.-]+(:[0-9]+)?(/.*)?$|^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$'
    
    if not re.match(url_pattern, url):
        return False, "Invalid URL format"
    
    if len(url) > 2048:
        return False, "URL too long (max 2048 characters)"
    
    return True, ""


def validate_text_length(text: str, min_length: int = 10, max_length: int = 10000) -> Tuple[bool, str]:
    """
    Validate text length.
    
    Args:
        text: Text to validate
        min_length: Minimum text length
        max_length: Maximum text length
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or not isinstance(text, str):
        return False, "Text must be a non-empty string"
    
    text = text.strip()
    
    if len(text) < min_length:
        return False, f"Text too short (minimum {min_length} characters)"
    
    if len(text) > max_length:
        return False, f"Text too long (maximum {max_length} characters)"
    
    return True, ""


def validate_company_name(name: str) -> Tuple[bool, str]:
    """
    Validate company name format.
    
    Args:
        name: Company name to validate
    
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not name or not isinstance(name, str):
        return False, "Company name must be a non-empty string"
    
    name = name.strip()
    
    if len(name) < 2:
        return False, "Company name too short (minimum 2 characters)"
    
    if len(name) > 200:
        return False, "Company name too long (maximum 200 characters)"
    
    # Allow alphanumeric, spaces, hyphens, and ampersands
    if not re.match(r'^[a-zA-Z0-9\s\-&.,\']+$', name):
        return False, "Company name contains invalid characters"
    
    return True, ""


def sanitize_string(text: str, max_length: int = None) -> str:
    """
    Sanitize user input string.
    Removes leading/trailing whitespace and optionally truncates.
    
    Args:
        text: Text to sanitize
        max_length: Maximum length after sanitization
    
    Returns:
        Sanitized string
    """
    if not isinstance(text, str):
        return ""
    
    text = text.strip()
    
    if max_length and len(text) > max_length:
        text = text[:max_length]
    
    return text


def is_safe_string(text: str) -> bool:
    """
    Check if string contains potentially dangerous patterns.
    
    Args:
        text: String to check
    
    Returns:
        True if string is safe, False otherwise
    """
    if not isinstance(text, str):
        return False
    
    # Check for SQL injection patterns
    sql_patterns = [
        r"('\s*OR\s*'|OR\s+1\s*=\s*1)",
        r"(;.*DROP|;.*DELETE|;.*UPDATE|;.*INSERT)",
        r"(UNION\s+SELECT|SELECT.*FROM)"
    ]
    
    text_upper = text.upper()
    for pattern in sql_patterns:
        if re.search(pattern, text_upper):
            return False
    
    # Check for script injection patterns
    if '<script' in text.lower() or 'javascript:' in text.lower():
        return False
    
    return True
