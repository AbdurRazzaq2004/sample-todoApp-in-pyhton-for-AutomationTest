import os
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()


def get_database_url():
    """Construct database URL from .env variables."""
    url = os.getenv("DATABASE_URL")
    if url:
        return url
    engine = os.getenv("DB_ENGINE", "postgresql")
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "postgres")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME", "todo_app")
    return f"{engine}://{user}:{password}@{host}:{port}/{name}"
