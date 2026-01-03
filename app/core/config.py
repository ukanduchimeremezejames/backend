import os
try:
    from pydantic_settings import BaseSettings
except Exception:
    from pydantic import BaseSettings

class Settings(BaseSettings):
    # Provide a sensible default for local dev using SQLite (aiosqlite)
    # Use lowercase field names for Pydantic v2 env parsing; expose UPPERCASE properties for backwards compatibility
    database_url: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./dev.db")
    beeline_repo_url: str = "https://github.com/Murali-group/Beeline"
    data_dir: str = "data/"
    clone_dir: str = "beeline_repo/"

    # pydantic v1 compatibility
    class Config:
        env_file = ".env"

    # pydantic v2 compatibility
    model_config = {"env_file": ".env"}

    # Backwards-compatible uppercase attributes
    @property
    def DATABASE_URL(self):
        return self.database_url

    @property
    def BEELINE_REPO_URL(self):
        return self.beeline_repo_url

    @property
    def DATA_DIR(self):
        return self.data_dir

    @property
    def CLONE_DIR(self):
        return self.clone_dir

settings = Settings()

# Normalize sqlite URL to use an async driver (aiosqlite) if user provided a sync sqlite URL
try:
    env_db = os.environ.get("DATABASE_URL")
    if isinstance(env_db, str) and env_db.startswith("sqlite://") and not env_db.startswith("sqlite+aiosqlite://"):
        fixed = env_db.replace("sqlite://", "sqlite+aiosqlite://", 1)
        os.environ["DATABASE_URL"] = fixed
        # Recreate settings so the normalized value is used
        settings = Settings()
except Exception:
    pass
