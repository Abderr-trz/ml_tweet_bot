"""Twitter client module for posting tweets via X API v2."""
from time import time
import tweepy
from config import API_CREDENTIALS
from retrying import retry

class TwitterClient:
    """Manages Twitter API interactions for posting tweets."""

    def __init__(self):
        """Initialize the Tweepy client with credentials."""
        self.client = tweepy.Client(
            consumer_key=API_CREDENTIALS["consumer_key"],
            consumer_secret=API_CREDENTIALS["consumer_secret"],
            access_token=API_CREDENTIALS["access_token"],
            access_token_secret=API_CREDENTIALS["access_token_secret"]
        )

    @retry(stop_max_attempt_number=3, wait_fixed=2000)  # Retry 3 times, 2s delay
    def post_tweet(self, tweet_text):
        """Post a tweet with retry logic and return the response."""
        try:
            response = self.client.create_tweet(text=tweet_text)
            return response
        except tweepy.TweepyException as e:
            print(f"Twitter posting error: {e}")
            if "Rate limit" in str(e):
                print("Rate limit hit. Waiting 15 minutes...")
                time.sleep(15 * 60)
            return None