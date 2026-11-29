import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _to_bool(value: str, default: bool = True) -> bool:
    if not value:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class Settings:
    base_url: str = os.getenv(
        "SALESFORCE_BASE_URL",
        "https://quesscrop-dev-ed.trailblaze.my.salesforce.com/",
    ).rstrip("/") + "/"
    username: str = os.getenv("SALESFORCE_USERNAME", "")
    password: str = os.getenv("SALESFORCE_PASSWORD", "")
    browser_name: str = os.getenv("PLAYWRIGHT_BROWSER", "chromium").lower()
    headless: bool = _to_bool(os.getenv("HEADLESS", "true"))
    slow_mo: int = int(os.getenv("SLOW_MO", "0"))


settings = Settings()
