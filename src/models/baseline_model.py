import sqlite3
import pandas as pd
from src.data.database import select_data

df = select_data("2021-01-01", "2026-12-01")
df.tail(20)
