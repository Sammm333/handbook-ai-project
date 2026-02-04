import os
from dotenv import load_dotenv

load_dotenv()

GROK_API_KEY = os.getenv("XAI_API_KEY")
MODEL_NAME = "grok-4-1-fast-reasoning"
MAX_TOKENS = 100000