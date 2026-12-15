
import os

class Config:
    BOT_TOKEN = os.environ["BOT_TOKEN"]
    API_ID = int(os.environ["API_ID"])
    API_HASH = os.environ["API_HASH"]
    AUTH_USERS = os.environ.get("AUTH_USERS", "")
    
