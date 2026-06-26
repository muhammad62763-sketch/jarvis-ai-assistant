import os
from dotenv import load_dotenv

load_dotenv()

ASSEMBLYAI_API_KEY = os.getenv("ASSEMBLYAI_API_KEY")
GROK_API_KEY = os.getenv("GROK_API_KEY")
DATABASE_URL = os.getenv("DATABASE_URL")
BACKEND_HOST = os.getenv("BACKEND_HOST", "0.0.0.0")
BACKEND_PORT = int(os.getenv("BACKEND_PORT", 8000))

GROK_BASE_URL = "https://api.x.ai/v1"
GROK_MODEL = "grok-3-fast"
