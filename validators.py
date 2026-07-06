import logging

# Set up logging for validation errors
logging.basicConfig(
    filename='logs/system.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def validate_weather_data(data):
    """
    Validates the incoming weather JSON data from the API client.
    Returns True if data passes all quality checks, False otherwise.
    """
    if not data:
        logging.error("Validation Failed: Clean payload data is empty or None.")
        return False
        
    try:
        # 1. Check for required JSON keys
        required_keys = ['name', 'main', 'weather']
        for key in required_keys:
            if key not in data:
                logging.error(f"Validation Failed: Missing required root key '{key}'")
                return False
                
        # 2. Check inner metrics keys
        metrics = data['main']
        if 'temp' not in metrics or 'humidity' not in metrics:
            logging.error("Validation Failed: Missing 'temp' or 'humidity' fields inside metrics block.")
            return False
            
        # 3. Validate logical ranges for numerical values
        temp_celsius = metrics['temp']
        humidity = metrics['humidity']
        city_name = data['name']
        
        # Real-world logical bounds checks (-50C to 60C)
        if not (-50.0 <= temp_celsius <= 60.0):
            logging.warning(f"Validation Alert: Extreme temperature value parsed for {city_name}: {temp_celsius}°C")
            return False
            
        # Humidity must be a valid percentage check (0% to 100%)
        if not (0 <= humidity <= 100):
            logging.error(f"Validation Failed: Invalid humidity percentage level parsed for {city_name}: {humidity}%")
            return False
            
        # If all checks pass smoothly
        logging.info(f"Validation Passed successfully for data schema tracking city: {city_name}")
        return True
        
    except Exception as e:
        logging.error(f"Validation Engine Exception processing structural mapping: {str(e)}")
        return False