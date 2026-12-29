"""Central configuration loaded from environment variables."""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

def _project_path(env_name: str, default: str) -> Path:
    """Resolve a configured path relative to the project root when needed."""
    raw = Path(os.getenv(env_name, default)).expanduser()
    return raw if raw.is_absolute() else BASE_DIR / raw

MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
AGENT_DB_PATH = _project_path("AGENT_DB_PATH", "data/agent_sessions.db")
NOTES_DB_PATH = _project_path("NOTES_DB_PATH", "data/notes.db")
DEFAULT_TIMEZONE = os.getenv("DEFAULT_TIMEZONE", "Asia/Kolkata")
HISTORY_RUNS = max(1, int(os.getenv("HISTORY_RUNS", "5")))
