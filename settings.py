import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')

SECRET_KEY = os.getenv('SECRET_KEY', 'yacut-dev-secret-key')
DATABASE_URI = os.getenv('DATABASE_URI', 'sqlite:///db.sqlite3')
DISK_TOKEN = os.getenv('DISK_TOKEN', '')
