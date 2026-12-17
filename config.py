"""Central configuration. Every value can be overridden with an environment variable so CI can change it."""
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent

BASE_URL = os.getenv("BASE_URL", "https://www.demoblaze.com/index.html")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "10"))
SCREENSHOT_DIR = Path(os.getenv("SCREENSHOT_DIR", ROOT_DIR / "reports" / "screenshots"))

DEMO_USER = os.getenv("DEMOBLAZE_USER", "StevenHuasupoma")
DEMO_PASSWORD = os.getenv("DEMOBLAZE_PASSWORD", "TEST001")


def require_credentials() -> tuple[str, str]:
    """Return the test account or fail fast with a clear message."""
    if not DEMO_USER or not DEMO_PASSWORD:
        raise RuntimeError(
            "Missing DEMOBLAZE_USER / DEMOBLAZE_PASSWORD. "
            "Export them locally or bind them from Jenkins credentials."
        )
    return DEMO_USER, DEMO_PASSWORD
