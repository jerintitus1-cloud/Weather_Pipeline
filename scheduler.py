import time
import logging
from datetime import datetime
import etl_pipeline
import reporter

# Set up logging for scheduler monitoring
logging.basicConfig(
    filename='logs/system.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def start_automated_pipeline(interval_seconds=60):
    """
    Runs the ETL pipeline and updates reports automatically 
    based on a designated time interval loop.
    """
    print(f"⏱️  Scheduler Daemon Started. Running every {interval_seconds} seconds. Press Ctrl+C to stop.")
    logging.info(f"Scheduler daemon initialized with a track interval loop of {interval_seconds} seconds.")
    
    try:
        while True:
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"\n⏱️  [SCHEDULER LOOP] Starting automated job cycle at {current_time}...")
            
            try:
                # 1. Trigger the live data collection execution
                etl_pipeline.extract_and_load_weather()
                
                # 2. Trigger an updated summary report generation
                reporter.generate_weather_report()
                
                logging.info("Scheduler successfully executed automated ETL pipeline cycle loop job.")
                
            except Exception as e:
                print(f"🚨 Scheduler Engine Error: {str(e)}")
                logging.error(f"Scheduler engine experienced a failure during job execution task: {str(e)}")
            
            # Pause the system until the next interval block triggers
            time.sleep(interval_seconds)
            
    except KeyboardInterrupt:
        print("\n🛑 Scheduler daemon safely stopped by the user.")
        logging.info("Scheduler background processing daemon shutdown safely via user interrupt.")

if __name__ == "__main__":
    # Runs the loop every 60 seconds when executed directly
    start_automated_pipeline(interval_seconds=60)