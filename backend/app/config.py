import os


def _database_url() -> str:
    url = os.getenv("DATABASE_URL", "sqlite:///./splitter.db")
    # Render and Supabase hand out postgres:// URLs, SQLAlchemy wants the driver spelled out
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            return "postgresql+psycopg://" + url[len(prefix):]
    return url


DATABASE_URL = _database_url()

JWT_SECRET = os.getenv("JWT_SECRET")
if not JWT_SECRET:
    if not DATABASE_URL.startswith("sqlite"):
        raise RuntimeError("Set JWT_SECRET before running against a real database")
    JWT_SECRET = "local-dev-secret-do-not-use-in-production"

TOKEN_DAYS = 7

CORS_ORIGINS = [
    origin.strip().rstrip("/")
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
