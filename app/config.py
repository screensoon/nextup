"""Runtime configuration."""
import os

def _env(name, default):
    return os.environ.get(f"SCREENSOON_{name}", os.environ.get(f"NEXTUP_{name}", default))

DATA_DIR = _env("DATA_DIR", "/data")
DB_PATH = os.path.join(DATA_DIR, "screensoon.db")
CACHE_DIR = os.path.join(DATA_DIR, "images")
KEY_PATH = os.path.join(DATA_DIR, "secret.key")

HOST = _env("HOST", "0.0.0.0")
PORT = int(_env("PORT", "8080"))

HTTPS_ONLY = _env("HTTPS_ONLY", "0").strip().lower() in {"1", "true", "yes", "on"}

SYNC_INTERVAL_HOURS = 12

DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "screensoon"
