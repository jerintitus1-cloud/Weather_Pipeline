import sqlite3
from datetime import datetime
import database
import api_client
from config import CITIES

# Safety thresholds for validation
TEMP_LIMIT = 35.0  # Alert threshold if temperature goes above 35°C

def validate_data(temp, humidity):
    """Validates weather metrics to ensure data quality."""
    if not (0 <= humidity <= 100):
        print(f"⚠️ Validation Failed: Extreme humidity value ({humidity}%). Skipping.")
        return False
    if not (-50 <= temp <= 60):
        print(f"⚠️ Validation Failed: Unrealistic temperature value ({temp}°C). Skipping.")
        return False
    return True

def check_and_trigger_alerts(cursor, city_id, city_name, temp):
    """Checks thresholds and writes a warning entry to the alerts table."""
    if temp > TEMP_LIMIT:
        alert_type = "HEAT_ALERT"
        alert_msg = f"Extreme heat detected in {city_name}: {temp}°C exceeds safety threshold of {TEMP_LIMIT}°C!"
        
        cursor.execute('''
            INSERT INTO alerts (city_id, alert_type, alert_message, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (city_id, alert_type, alert_msg, datetime.now().strftime('%Y-%m-%d %H:%M:%S')))
        
        print(f"🚨 ALERT TRIGGERED: {alert_msg}")

def extract_and_load_weather():
    """Extracts data from the API, transforms it, validates it, and loads it with alerts."""
    conn = database.get_connection()
    cursor = conn.cursor()
    
    print(f"\n--- Starting Smart ETL Process at {datetime.now()} ---")
    
    for city in CITIES:
        raw_data = api_client.fetch_weather_data(city)
        if not raw_data:
            continue
            
        try:
            city_name = raw_data['name']
            country = raw_data['sys']['country']
            lat = raw_data['coord']['lat']
            lon = raw_data['coord']['lon']
            
            temp = raw_data['main']['temp']
            humidity = raw_data['main']['humidity']
            pressure = raw_data['main']['pressure']
            wind_speed = raw_data['wind']['speed']
            description = raw_data['weather'][0]['description']
            
            # --- DATA VALIDATION STEP ---
            if not validate_data(temp, humidity):
                continue  # Drops bad records instantly
            
            # --- DATABASE LOAD STEP ---
            cursor.execute('''
                INSERT OR IGNORE INTO cities (city_name, country, latitude, longitude)
                VALUES (?, ?, ?, ?)
            ''', (city_name, country, lat, lon))
            
            cursor.execute('SELECT city_id FROM cities WHERE city_name = ?', (city_name,))
            city_id = cursor.fetchone()[0]
            
            cursor.execute('''
                INSERT INTO weather_metrics (city_id, timestamp, temperature_c, humidity, pressure_hpa, wind_speed_mps, condition_description)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (city_id, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), temp, humidity, pressure, wind_speed, description))
            
            print(f"💾 Saved metrics to database for {city_name} (ID: {city_id}).")
            
            # --- ALERTING LOGIC STEP ---
            check_and_trigger_alerts(cursor, city_id, city_name, temp)
            
        except KeyError as e:
            print(f"❌ Transformation Error for {city}: Missing field {e}")
            
    conn.commit()
    conn.close()
    print("--- Smart ETL Process Finished Successfully ---")

if __name__ == "__main__":
    database.setup_database()
    extract_and_load_weather()