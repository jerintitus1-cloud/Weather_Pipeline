import time
import database
import etl_pipeline
import analytics

def run_production_pipeline():
    print("==============================================")
    print("      🛰️ WEATHER DATA PIPELINE SYSTEM         ")
    print("==============================================")
    
    # 1. Initialize the system storage
    print("\n[STEP 1/3] Verifying Database Architecture...")
    database.setup_database()
    
    # 2. Execute the automated ETL sequence
    print("\n[STEP 2/3] Launching Live Data Extraction...")
    etl_pipeline.extract_and_load_weather()
    
    # 3. Wait a moment for database commits, then run reporting
    time.sleep(1)
    print("\n[STEP 3/3] System Operations complete. Fetching Report...")
    analytics.generate_weather_report()
    
    print("\n✅ System Cycle Complete. Monitoring Passive.")

if __name__ == "__main__":
    run_production_pipeline()