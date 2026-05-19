import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "your-secret-key")
    DB_PASSWORD = "postgre123"
    SQLALCHEMY_DATABASE_URI = f"postgresql://postgres:postgre123@localhost:5432/taskmanager"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    PERMANENT_SESSION_LIFETIME = timedelta(hours=24)
