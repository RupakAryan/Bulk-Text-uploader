"""Fail-fast environment configuration. Set secrets on your hosting provider."""
import os

class Config:
    BOT_TOKEN = os.environ.get("BOT_TOKEN", "").strip()
    API_HASH = os.environ.get("API_HASH", "").strip()
    API_ID = int(os.environ.get("API_ID", "0"))
    AUTH_USERS = os.environ.get("AUTH_USERS", "")

    @classmethod
    def validate(cls):
        missing = [key for key in ("BOT_TOKEN", "API_ID", "API_HASH")
                   if not os.environ.get(key)]
        if missing:
            raise RuntimeError("Missing environment variables: " + ", ".join(missing))
