"""ML text generation module using DistilGPT-2."""
from transformers import pipeline
import torch
from config import ML_MODEL, DEVICE, MAX_TWEET_LENGTH, PROMPT
import random

class MLGenerator:
    """Handles text generation for tweets using a pre-trained model."""

    def __init__(self):
        """Initialize the text generation pipeline."""
        self.generator = pipeline(
            "text-generation",
            model=ML_MODEL,
            device=DEVICE  # -1 for CPU
        )
        self.prompts = [
            "Write a short tweet about machine learning:",
            "Tweet about AI automation:",
            "Share a quick thought on ML advancements:"
        ]

    def generate_tweet(self):
        """Generate a tweet, ensuring it fits X limits with dynamic prompts."""
        try:
            prompt = random.choice(self.prompts)
            generated = self.generator(
                prompt,
                max_new_tokens=50,  # Explicitly set to control length
                num_return_sequences=1,
                truncation=True
            )[0]["generated_text"]
            tweet_text = generated.replace(prompt, "").strip()[:MAX_TWEET_LENGTH]
            if not tweet_text or len(tweet_text) < 10:
                tweet_text = "Exploring ML with #xAI! #Automation"
            return tweet_text + " #xAI"  # Add default hashtag
        except Exception as e:
            print(f"ML generation error: {e}")
            return "Automated ML tweet! #xAI"