import sqlite3
from src.paths import CLEAN_DATA_DIR, DATABASE_DIR

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DATABASE_PATH)

conn.close()