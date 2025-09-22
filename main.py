"""Main entry point for the ML Tweet Bot."""
import os
from logging_setup import setup_logger
from ml_generator import MLGenerator
from twitter_client import TwitterClient
from scheduler import Scheduler

def main():
    """Initialize and run the ML Tweet Bot."""
    logger = setup_logger()
    try:
        # Initialize components
        ml_generator = MLGenerator()
        twitter_client = TwitterClient()

        # Define posting function
        def post_tweet():
            tweet_text = ml_generator.generate_tweet()
            response = twitter_client.post_tweet(tweet_text)
            if response:
                logger.info(f"Posted: '{tweet_text}' | ID: {response.data['id']}")
                print(f"Posted: '{tweet_text}' | ID: {response.data['id']}")

        # Start scheduler
        scheduler = Scheduler(post_tweet)
        scheduler.run()
    except Exception as e:
        logger.error(f"Bot failed to start: {e}")
        print(f"Bot failed to start: {e}")

    # Optional: Post-run log analysis
    with open(os.path.join("logs", "twitter_ml_post.log"), 'r') as f:
        successes = sum(1 for line in f if 'Posted' in line)
    print(f"Total successful posts since last run: {successes}")

if __name__ == "__main__":
    main()