"""
SakaKeja Backend Configuration
Loads environment variables from .env file using python-dotenv.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Base directory of the project
BASE_DIR = Path(__file__).resolve().parent.parent

# Load .env file from root
load_dotenv(dotenv_path=BASE_DIR / ".env")

class Config:
    """Central configuration class encapsulating application settings."""
    DB_HOST: str = os.getenv("DB_HOST", "localhost")
    DB_PORT: int = int(os.getenv("DB_PORT", "3306"))
    DB_USER: str = os.getenv("DB_USER", "root")
    DB_PASSWORD: str = os.getenv("DB_PASSWORD", "")
    DB_NAME: str = os.getenv("DB_NAME", "sakakeja")

    SERVER_HOST: str = os.getenv("SERVER_HOST", "127.0.0.1")
    SERVER_PORT: int = int(os.getenv("SERVER_PORT", "8000"))
    JWT_SECRET: str = os.getenv("JWT_SECRET", "sakakeja_development_secret_key_2026")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")

    @classmethod
    def get_db_config(cls) -> dict:
        """Returns database connection parameters as a dictionary for mysql.connector."""
        return {
            "host": cls.DB_HOST,
            "port": cls.DB_PORT,
            "user": cls.DB_USER,
            "password": cls.DB_PASSWORD,
            "database": cls.DB_NAME,
            "autocommit": True,
        }
