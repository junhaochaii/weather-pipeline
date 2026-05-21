# Import pandas library for data manipulation and analysis
import pandas as pd

# Define a function that transforms raw weather data into a structured DataFrame
def transform_weather_data(data, city=None):
    # Extract the "hourly" key from the API response containing hourly forecast arrays
    hourly = data["hourly"]

    # Create a pandas DataFrame with 4 columns by mapping hourly data into a tabular format
    df = pd.DataFrame({
        "timestamp": hourly["time"],  # Hourly timestamps (ISO 8601 format)
        "temperature": hourly["temperature_2m"],  # Hourly temperature values in Celsius
        "precipitation": hourly["precipitation"],  # Hourly precipitation amounts in mm
        "showers": hourly["showers"]  # Hourly shower amounts in mm
    })

    # Add a "city" column if a city name is provided
    if city:
        df["city"] = city

    # Return the structured DataFrame
    return df