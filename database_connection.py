import sqlite3
from pathlib import Path
from logger import tracker

BASE_DIR = Path(__file__).parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "hospital.db"
SCHEMA_FILE = DB_DIR / "schema.sql"


def ConnectDb():
    tracker.UpdateSession("INFO", "Check for Database")

    if not CheckDb(DB_PATH):
        tracker.UpdateSession("WARNING", "Database not found")
        tracker.UpdateSession("INFO", "Creating database")
        CreateDb(DB_PATH)

    tracker.UpdateSession("INFO", "Connecting to Database")
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    tracker.UpdateSession("INFO", "Database Connected")
    return conn


def CheckDb(path: Path) -> bool:
    exists = path.exists()
    if exists:
        tracker.UpdateSession("INFO", "Database file was Found")
    return exists


def CreateDb(path: Path):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(path)

        if SCHEMA_FILE.exists():
            with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
                conn.executescript(file.read())
            tracker.UpdateSession("INFO", "Database schema initialized")

        else:
            tracker.UpdateSession("WARNING", "Schema file not found")
            tracker.UpdateSession("WARNING", "Created empty database")
        conn.close()

    except PermissionError as e:
        tracker.UpdateSession("ERROR", f"Cannot Create the Database - {e}")