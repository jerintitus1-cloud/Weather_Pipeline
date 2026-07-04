import sqlite3

DB_NAME = "weather_data.db"

def get_connection():
    """Establishes and returns a connection to the SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON;") # Enforces clean data links
    return conn

def setup_database():
    """Creates 3 normalized tables for our pipeline."""
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Cities Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cities (
            city_id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_name TEXT NOT NULL UNIQUE,
            country TEXT,
            latitude REAL,
            longitude REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 2. Weather Metrics Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS weather_metrics (
            record_id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_id INTEGER,
            timestamp TIMESTAMP NOT NULL,
            temperature_c REAL,
            humidity INTEGER,
            pressure_hpa REAL,
            wind_speed_mps REAL,
            condition_description TEXT,
            FOREIGN KEY (city_id) REFERENCES cities (city_id) ON DELETE CASCADE
        )
    ''')
    
    # 3. Alerts Table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS alerts (
            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
            city_id INTEGER,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            alert_type TEXT NOT NULL,
            alert_message TEXT NOT NULL,
            FOREIGN KEY (city_id) REFERENCES cities (city_id) ON DELETE CASCADE
        )
    ''')
    
    conn.commit()
    conn.close()
    print("🚀 Database initialized successfully with 3 normalized tables!")

if __name__ == "__main__":
    setup_database()