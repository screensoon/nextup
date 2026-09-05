"""Runtime configuration."""
import os

DATA_DIR = os.environ.get("SCREENSOON_DATA_DIR", "/data")
DB_PATH = os.path.join(DATA_DIR, "screensoon.db")
CACHE_DIR = os.path.join(DATA_DIR, "images")
KEY_PATH = os.path.join(DATA_DIR, "secret.key")

HOST = os.environ.get("SCREENSOON_HOST", "0.0.0.0")
PORT = int(os.environ.get("SCREENSOON_PORT", "8080"))

HTTPS_ONLY = os.environ.get("SCREENSOON_HTTPS_ONLY", "0").strip().lower() in {"1", "true", "yes", "on"}

SYNC_INTERVAL_HOURS = int(os.environ.get("SCREENSOON_SYNC_HOURS", "12"))

DEFAULT_USERNAME = "admin"
DEFAULT_PASSWORD = "screensoon"
