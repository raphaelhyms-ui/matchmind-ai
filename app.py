
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "matchmind-dev-key")
    DEBUG = os.getenv("DEBUG", "False").lower() == "true"
    SPORTS_API_KEY = os.getenv("SPORTS_API_KEY", "")
    SPORTS_API_URL = os.getenv("SPORTS_API_URL", "")
    
    
