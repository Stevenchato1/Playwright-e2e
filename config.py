"""Central configuration. Every value can be overridden with an environment variable so CI can change it."""
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent


def _load_dotenv(path: Path) -> None:
    """Load KEY=VALUE lines from a local .env file (git-ignored).

    Real environment variables win, so Jenkins credentials always take precedence.
    """
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


_load_dotenv(ROOT_DIR / ".env")

BASE_URL = os.getenv("BASE_URL", "https://www.demoblaze.com/index.html")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "10"))
SCREENSHOT_DIR = Path(os.getenv("SCREENSHOT_DIR", ROOT_DIR / "reports" / "screenshots"))

DEMO_USER = os.getenv("DEMOBLAZE_USER", "")
DEMO_PASSWORD = os.getenv("DEMOBLAZE_PASSWORD", "")


def require_credentials() -> tuple[str, str]:
    """Return the test account or fail fast with a clear message."""
    if not DEMO_USER or not DEMO_PASSWORD:
        raise RuntimeError(
            "Missing DEMOBLAZE_USER / DEMOBLAZE_PASSWORD. "
            "Locally: copy .env.example to .env and fill it in (or export the variables). "
            "In Jenkins: bind them from the 'demoblaze-test-account' credential."
        )
    return DEMO_USER, DEMO_PASSWORD
