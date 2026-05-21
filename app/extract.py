# Import the requests library to make HTTP requests to external APIs
import requests

# Define the base URL for the Open-Meteo weather API
BASE_URL = "https://api.open-meteo.com/v1/forecast"

# Define a function that fetches weather data for a given latitude and longitude
def fetch_weather(lat, lon):
    # Create a dictionary of query parameters for the API request
    params = {
        "latitude": lat,  # Latitude coordinate of the location
        "longitude": lon,  # Longitude coordinate of the location
        "hourly": "temperature_2m,precipitation,showers",  # Request hourly temperature, precipitation, and showers data
        "forecast_days": 1  # Request forecast for 1 day
    }

    # Send a GET request to the API with the specified parameters
    response = requests.get(BASE_URL, params=params)

    # Check if the HTTP response indicates an error; raise an exception if it does
    response.raise_for_status()

    # Parse the response as JSON and return it as a Python dictionary
    return response.json()