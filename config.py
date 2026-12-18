from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
DB_DIR = BASE_DIR / "database"
for directory in (DATA_DIR, REPORTS_DIR, DB_DIR):
    directory.mkdir(parents=True, exist_ok=True)

FIFA_STANDINGS_URL = os.getenv(
    "FIFA_STANDINGS_URL",
    "https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/standings",
)
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "phi3")
GMAIL_SENDER = os.getenv("GMAIL_SENDER", "")
GMAIL_RECIPIENTS = [x.strip() for x in os.getenv("GMAIL_RECIPIENTS", "").split(",") if x.strip()]
GMAIL_CREDENTIALS_FILE = os.getenv("GMAIL_CREDENTIALS_FILE", "credentials.json")
GMAIL_TOKEN_FILE = os.getenv("GMAIL_TOKEN_FILE", "token.json")
