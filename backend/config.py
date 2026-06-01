import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY  = os.getenv("SECRET_KEY", "dev-secret-change-me")
    MONGO_URI   = os.getenv("MONGO_URI", "")
    NVD_API_KEY = os.getenv("NVD_API_KEY", "")
    FLASK_ENV   = os.getenv("FLASK_ENV", "development")
    DEBUG       = FLASK_ENV == "development"