import os
from pathlib import Path
from dotenv import load_dotenv

# Find the project root directory
ROOT_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env
env_path = ROOT_DIR / ".env"
load_dotenv(dotenv_path=env_path)

# App Configuration Settings
APP_NAME = os.getenv("APP_NAME", "SmartCampus")
API_KEY = os.getenv("API_KEY", "YOUR_API_KEY_HERE")
SECRET_KEY = os.getenv("SECRET_KEY", "CHANGE_THIS_SECRET_KEY_FOR_SECURITY")

# Database Paths
DATABASE_PATH = os.getenv("DATABASE_PATH", "database/users.json")
USERS_DB_PATH = ROOT_DIR / DATABASE_PATH
CAMPUS_DB_PATH = ROOT_DIR / "database" / "campus.json"

# Fallback initializer to ensure DB directory exists
USERS_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
