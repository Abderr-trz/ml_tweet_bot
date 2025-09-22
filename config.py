"""Configuration settings for the ML Tweet Bot."""
import os

# X API Credentials (Replace with your values from X Developer Portal)
API_CREDENTIALS = {
    "consumer_key": "API Key",
    "consumer_secret": "API Key Secret ",
    "access_token": "Access Token",
    "access_token_secret": "Access Token Secret"
}

# ML and General Settings
ML_MODEL = "distilgpt2"  # Lightweight GPT-2 variant
DEVICE = -1  # -1 for CPU (free, no GPU needed)
MAX_TWEET_LENGTH = 280  # X character limit
PROMPT = "Write a short tweet about machine learning or automation:"
POST_TIME = "10:00"  # Daily post time (24h format, local time)
LOG_FILE = os.path.join("logs", "twitter_ml_post.log")  # Log file path