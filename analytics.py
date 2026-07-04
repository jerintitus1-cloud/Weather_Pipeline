import sqlite3
import database

def generate_weather_report():
    """Queries the database to calculate metrics and print a clean summary report."""
    conn = database.get_connection()
    cursor = conn.cursor()
    
    print("\n==================================================")
    print("       📊 WEEKLY WEATHER ANALYTICS REPORT        ")
    print("==================================================\n")
    
    # 1. Calculate Average Temperature and Humidity per City
    print("📈 [CITY METRIC AVERAGES]")
    cursor.execute('''
        SELECT c.city_name, 
               ROUND(AVG(w.temperature_c), 2) as avg_temp, 
               ROUND(AVG(w.humidity), 1) as avg_humidity,
               COUNT(w.record_id) as total_readings
        FROM cities c
        JOIN weather_metrics w ON c.city_id = w.city_id
        GROUP BY c.city_name
    ''')
    
    city_stats = cursor.fetchall()
    print(f"{'City':<15} | {'Avg Temp (°C)':<14} | {'Avg Humidity (%)':<16} | {'Total Readings':<14}")
    print("-" * 68)
    for row in city_stats:
        print(f"{row[0]:<15} | {row[1]:<14} | {row[2]:<16} | {row[3]:<14}")
        
    print("\n--------------------------------------------------\n")
    
    # 2. Fetch Recent System Alerts
    print("🚨 [RECENT SECURITY & WEATHER ALERTS]")
    cursor.execute('''
        SELECT c.city_name, a.alert_type, a.alert_message, a.timestamp
        FROM alerts a
        JOIN cities c ON a.city_id = c.city_id
        ORDER BY a.timestamp DESC
        LIMIT 5
    ''')
    
    alerts = cursor.fetchall()
    if not alerts:
        print("✅ No active alerts triggered in the system.")
    else:
        for row in alerts:
            print(f"[{row[3]}] {row[1]} in {row[0]}: {row[2]}")
            
    print("\n==================================================")
    conn.close()

if __name__ == "__main__":
    generate_weather_report()