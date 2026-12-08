import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")

LLM_PROVIDER_URL = os.environ.get("LLM_PROVIDER_URL", "")
MODEL_NAME = os.environ.get("MODEL_NAME", "")
