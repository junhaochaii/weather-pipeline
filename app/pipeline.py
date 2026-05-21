from extract import fetch_weather
from transform import transform_weather_data
from load import load_to_postgres

def run_pipeline():

    singapore_lat = 1.3521
    singapore_lon = 103.8198

    raw_data = fetch_weather(singapore_lat, singapore_lon)

    df = transform_weather_data(raw_data, "Singapore")

    load_to_postgres(df)

    print("Pipeline completed successfully!")

if __name__ == "__main__":
    run_pipeline()