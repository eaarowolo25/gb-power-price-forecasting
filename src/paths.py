from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = PROJECT_ROOT/"src"

DATA_DIR = PROJECT_ROOT/"data"
CLEAN_DATA_DIR = DATA_DIR/"clean"

DATABASE_DIR = PROJECT_ROOT/"database"

DATABASE_PATH = DATABASE_DIR/"gb_price.db"