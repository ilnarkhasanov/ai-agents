import os

from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER_URL = os.getenv("LLM_PROVIDER_URL", "")
MODEL_NAME = os.getenv("MODEL_NAME", "")

