"""Scheduling module for automating tweet posts."""
import schedule
import time
from logging_setup import setup_logger

class Scheduler:
    """Manages the scheduling of tweet posts."""

    def __init__(self, post_function):
        """Initialize with the function to schedule."""
        self.post_function = post_function
        self.logger = setup_logger()

    def run(self):
        """Schedule the post function and run the scheduler loop."""
        schedule.every().day.at("10:54").do(self.post_function)
        self.logger.info(f"Scheduler started, posting at 09:22 daily.")
        print(f"Scheduler started, posting at 10:00 daily. Ctrl+C to stop.")
        while True:
            schedule.run_pending()
            time.sleep(60)  # Check every minute