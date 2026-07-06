import os
import time
import sqlite3
import logging
import requests
from config import BASE_URL

# Set up logging for monitoring services
logging.basicConfig(
    filename='logs/system.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def check_system_health(db_name="weather_data.db"):
    """
    Performs real-time diagnosis on core pipeline infrastructure components.
    """
    print("🖥️  [MONITOR MODULE] Running core health check diagnostics...")
    health_status = {"database": "OFFLINE", "api_connectivity": "OFFLINE"}
    
    # 1. Check Database File Integrity
    if os.path.exists(db_name):
        try:
            conn = sqlite3.connect(db_name)
            cursor = conn.cursor()
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            conn.close()
            
            if len(tables) >= 2:  # Verifies operational tables exist
                health_status["database"] = "HEALTHY"
            else:
                health_status["database"] = "DEGRADED (Missing Structural Schema Tables)"
        except Exception as e:
            health_status["database"] = f"CRITICAL ERROR ({str(e)})"
    else:
        health_status["database"] = "MISSING (Database file has not been initialized)"

    # 2. Check External API Host Ingestion Latency
    try:
        start_time = time.time()
        # Simple head ping check to target URL endpoint root
        response = requests.head(BASE_URL, timeout=5)
        latency = round((time.time() - start_time) * 1000, 2)
        
        # OpenWeatherMap endpoint roots generally return 200 or 401 (unauthorized without key) if alive
        if response.status_code in [200, 401]:
            health_status["api_connectivity"] = f"ONLINE (Ping Latency: {latency}ms)"
        else:
            health_status["api_connectivity"] = f"UNEXPECTED RESPONSE STATUS ({response.status_code})"
    except requests.RequestException as e:
        health_status["api_connectivity"] = f"UNREACHABLE NET ACCESSIBILITY ({str(e)})"

    # Print Dashboard diagnostic metrics out to the console terminal interface
    print("\n==================================================")
    print("         🖥️  SYSTEM HEALTH DIAGNOSTICS            ")
    print("==================================================")
    print(f"📁 Local Storage DB Integrity : {health_status['database']}")
    print(f"🌐 Remote API Endpoint Status : {health_status['api_connectivity']}")
    print("==================================================\n")
    
    logging.info(f"System health check completed. DB: {health_status['database']} | API: {health_status['api_connectivity']}")
    return health_status

if __name__ == "__main__":
    # Test diagnostics run standalone
    check_system_health()