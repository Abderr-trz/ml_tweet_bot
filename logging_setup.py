"""Logging configuration for the ML Tweet Bot."""
import logging
import os
from config import LOG_FILE

def setup_logger():
    """Configure and return a logger instance."""
    if not os.path.exists(os.path.dirname(LOG_FILE)):
        os.makedirs(os.path.dirname(LOG_FILE))
    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger(__name__)