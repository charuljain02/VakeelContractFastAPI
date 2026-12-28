
from dotenv import load_dotenv
from pathlib import Path
import os

# Locate .env in the same folder as this config.py file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

MONGODB_URI = os.getenv("MONGODB_URI")

if not MONGODB_URI:
    raise ValueError("MONGODB_URI not found in .env")


ALLOWED_EXTENSIONS= [".pdf",".txt"]
MAX_FILE_SIZE_MB = 10
UPLOAD_DIR="uploads"

GEMINI_API_KEY= os.getenv("GEMINI_API_KEY")
