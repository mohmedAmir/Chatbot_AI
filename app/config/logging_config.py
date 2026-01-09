# app/config/logging_config.py
import logging
import os

# if the logs directory does not exist, create it
LOG_DIR = "logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

# log file path
LOG_FILE = os.path.join(LOG_DIR, "app.log")

# main logging configuration
logging.basicConfig(
    level=logging.INFO,  
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),   # save logs to file
        logging.StreamHandler()          # show logs in console
    ]
)

# create a default Logger object that can be called anywhere
logger = logging.getLogger("ChatbotAI")
