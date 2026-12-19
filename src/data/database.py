import sqlite3
from src.paths import CLEAN_DATA_DIR, DATABASE_DIR, DATABASE_PATH
import pandas as pd
import datetime

def create_database():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DATABASE_PATH)

    conn.close()
    print(f'Database created at: {DATABASE_PATH}')

def create_prices_table (DATABASE_PATH=DATABASE_PATH):

    df = pd.read_csv(CLEAN_DATA_DIR/"gb_day_ahead_hourly_imrp_price.csv")
    df = df[['settlement_date', 'timestamp_utc', 'settlement_period', 'price']]

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS gb_da_power_prices (
            settlement_date text NOT NULL,
            timestamp_utc text PRIMARY KEY,
            settlement_period integer NOT NULL,
            price real NOT NULL,
            UNIQUE (settlement_date, settlement_period)
        )
        """
    )
    
    df.to_sql("gb_da_power_prices", conn, if_exists="append", index=False)
    conn.commit()
    print(conn.execute("SELECT COUNT(*) FROM gb_da_power_prices").fetchone())
    conn.close()


def select_data(date_from: str, date_to: str, DATEBASE_PATH=DATABASE_PATH) -> pd.DataFrame:
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    last_date = datetime.date.fromisoformat(date_to) + datetime.timedelta(days=1)

    df = pd.read_sql_query(
        """
        SELECT * FROM gb_da_power_prices
        WHERE settlement_date >= ? AND
        settlement_date < ?
        ORDER BY timestamp_utc
        """,
        conn,
        params=(date_from, last_date.isoformat()),
    )
    conn.close()
    return df


if __name__ == "__main__":
    create_database()
    create_prices_table()

