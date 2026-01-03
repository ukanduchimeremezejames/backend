import asyncio
import sys
from pathlib import Path

# This script initializes the DB using the app's init_db() routine.
# Usage: activate your venv, then run: python create_db.py

try:
    from app.core.config import settings
    from app.core.database import init_db
except Exception as exc:
    print("Failed importing app modules:", exc)
    sys.exit(1)

async def main():
    # Create .env if missing so settings picks up a sensible default
    env_path = Path('.env')
    if not env_path.exists():
        print(".env not found — writing default DATABASE_URL=sqlite+aiosqlite:///./dev.db")
        env_path.write_text('DATABASE_URL=sqlite+aiosqlite:///./dev.db\n', encoding='utf8')

    print("Using DATABASE_URL:", settings.DATABASE_URL)

    # Quick check for aiosqlite
    try:
        import aiosqlite  # type: ignore
    except Exception:
        print("Warning: 'aiosqlite' is not installed. If init_db fails, run: python -m pip install aiosqlite")

    try:
        await init_db()
    except Exception as e:
        print("init_db failed:", e)
        raise

    if settings.DATABASE_URL.startswith("sqlite"):
        # get path part
        path = settings.DATABASE_URL.split("///")[-1] if "///" in settings.DATABASE_URL else settings.DATABASE_URL.split("://")[-1]
        p = Path(path)
        print("DB path:", p.resolve())
        print("Exists:", p.exists())
        if p.exists():
            print("DB file size:", p.stat().st_size)

    print("Done — database initialized.")

if __name__ == '__main__':
    asyncio.run(main())
