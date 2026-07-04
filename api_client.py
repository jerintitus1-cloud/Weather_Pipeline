import requests
import json
from config import API_KEY, BASE_URL

def fetch_weather_data(city_name):
    """Fetches real-time weather data for a specific city from OpenWeatherMap."""
    params = {
        'q': city_name,
        'appid': API_KEY,
        'units': 'metric'  # Keeps temperatures in Celsius
    }
    
    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        
        # This checks if the response was successful (HTTP Status 200)
        response.raise_for_status() 
        
        data = response.json()
        print(f"✅ Successfully fetched data for {city_name}!")
        return data
        
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred for {city_name}: {http_err}")
    except Exception as err:
        print(f"❌ An error occurred for {city_name}: {err}")
        
    return None

if __name__ == "__main__":
    # Test our function with a single city
    print("Testing API Client...")
    test_data = fetch_weather_data("Chennai")
    if test_data:
        # Print it cleanly so it looks nice in the terminal
        print(json.dumps(test_data, indent=4))