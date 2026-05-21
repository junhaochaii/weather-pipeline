from sqlalchemy import create_engine

DB_URL = "postgresql://admin:password@localhost:5432/weather_db"

engine = create_engine(DB_URL)

def load_to_postgres(df):
    df.to_sql(
        "weather_snapshots",
        engine,
        if_exists="append",
        index=False
    )