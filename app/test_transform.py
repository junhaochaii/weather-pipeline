# Import the fetch_weather function from the extract module
from extract import fetch_weather
# Import the transform_weather_data function from the transform module
from transform import transform_weather_data

# Define a list of cities with their names and coordinates (latitude, longitude)
cities = [
    ("Singapore", 1.2897, 103.8501),
    ("Tokyo", 35.6762, 139.6503),
    ("London", 51.5072, -0.1276)
]

# Loop through each city in the list
for city, lat, lon in cities:
    # Print a message indicating which city's weather is being fetched
    print(f"\nFetching weather data for {city}...")

    # Call fetch_weather to get raw weather data from the API for this city
    raw_data = fetch_weather(lat, lon)

    # Transform the raw data into a structured pandas DataFrame
    df = transform_weather_data(raw_data)

    # Add a new "city" column to the DataFrame with the city name
    df["city"] = city

    # Print the first 5 rows of the DataFrame to display the results
    print(df.head())