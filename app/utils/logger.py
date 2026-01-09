# app/utils/logger.py
import logging
from app.config import logging_config

# Function to get a logger instance
def get_logger(name: str) -> logging.Logger:
    
    # Return a configured logger instance.
    # The logging configuration is loaded once from logging_config.
    
    logger = logging.getLogger(name)
    logger.propagate = True
    return logger
