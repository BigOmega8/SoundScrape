import logging
from logging.handlers import RotatingFileHandler
import sys
from pathlib import Path

# check if log directory exists, if not - create it
BASE_DIR = Path(__file__).resolve().parent.parent
log_path = BASE_DIR / "logs"
log_path.mkdir(parents=True, exist_ok=True)

# logger creation
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

if not logger.handlers:
    # This is to set a specific format
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # stream handler creation: this is to show logs on the console
    stream_handler = logging.StreamHandler(stream=sys.stdout)
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(formatter)

    # create rotating file handler: this is to create backups of size 5 MB
    rotating_file_handler = RotatingFileHandler(log_path / 'app.log', maxBytes=5000000, backupCount=3)
    rotating_file_handler.setFormatter(formatter)

    # add both handlers to the logger object
    logger.addHandler(stream_handler)
    logger.addHandler(rotating_file_handler)




















"""
import logging
import sys
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name="soundscrape", log_file="app.log", level=logging.INFO):
    # 1. Create a formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 2. Handler 1: Console (Print to screen)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    # 3. Handler 2: File (Save to disk, rotate after 5MB)
    if not os.path.exists("logs"):
        os.makedirs("logs")
        
    file_handler = RotatingFileHandler(
        f"logs/{log_file}", maxBytes=5*1024*1024, backupCount=3
    )
    file_handler.setFormatter(formatter)

    # 4. Get the logger and add handlers
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Avoid adding handlers multiple times if function is called twice
    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
"""
