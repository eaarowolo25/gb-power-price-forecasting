import sqlite3
import pandas as pd
from src.data.database import select_data

df = select_data("2021-01-01", "2026-12-01")

df['timestamp_utc'] = pd.to_datetime(df['timestamp_utc'])

df_2026 = df.loc[df['settlement_date'] >= '2026-01-01'].reset_index(drop=True)
df_2026.head() #the settlement periods are weird

df.head()