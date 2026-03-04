"""
Logging utilities for InternTrust backend.
Provides consistent logging across all modules.
"""

import logging
import sys
from datetime import datetime


def get_logger(name: str) -> logging.Logger:
    """
    Get a configured logger instance.
    
    Args:
        name: Logger name (usually __name__)
    
    Returns:
        Configured logger instance
    """
    logger = logging.getLogger(name)
    
    # Only configure if not already configured
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        console_handler.setFormatter(formatter)
        
        logger.addHandler(console_handler)
    
    return logger


class ServiceLogger:
    """Wrapper for service-level logging."""
    
    def __init__(self, service_name: str):
        self.logger = get_logger(service_name)
        self.service_name = service_name
    
    def info(self, message: str, **kwargs):
        """Log info level message."""
        self.logger.info(f"[{self.service_name}] {message}", **kwargs)
    
    def error(self, message: str, **kwargs):
        """Log error level message."""
        self.logger.error(f"[{self.service_name}] {message}", **kwargs)
    
    def warning(self, message: str, **kwargs):
        """Log warning level message."""
        self.logger.warning(f"[{self.service_name}] {message}", **kwargs)
    
    def debug(self, message: str, **kwargs):
        """Log debug level message."""
        self.logger.debug(f"[{self.service_name}] {message}", **kwargs)
