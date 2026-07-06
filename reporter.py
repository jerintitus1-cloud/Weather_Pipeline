import os
import sqlite3
import logging
from datetime import datetime

# Set up logging for reporting operations
logging.basicConfig(
    filename='logs/system.log', 
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def generate_weather_report(db_name="weather_data.db", output_folder="reports"):
    """
    Queries the normalized relational tables to compute mathematical trends 
    and writes an executive text summary report out to disk storage.
    """
    os.makedirs(output_folder, exist_ok=True)
    report_filename = f"{output_folder}/weather_summary_{datetime.now().strftime('%Y%m%d')}.txt"
    
    try:
        # Connect safely to the SQLite database instance
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        
        # SQL query to extract averages grouped by city
        query = """
            SELECT city_name, ROUND(AVG(temperature), 2), ROUND(AVG(humidity), 2), COUNT(*)
            FROM weather_metrics
            GROUP BY city_name;
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        
        # Build the structural text interface summary report content
        report_content = []
        report_content.append("==================================================")
        report_content.append("        📊 WEEKLY WEATHER ANALYTICS REPORT        ")
        report_content.append("==================================================")
        report_content.append(f"Generated On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        report_content.append(f"{'City':<15} | {'Avg Temp (°C)':<15} | {'Avg Humidity (%)':<16} | {'Total Readings':<14}")
        report_content.append("-" * 70)
        
        for row in rows:
            city, avg_temp, avg_humidity, total_readings = row
            report_content.append(f"{city:<15} | {avg_temp:<15} | {avg_humidity:<16} | {total_readings:<14}")
            
        report_content.append("\n==================================================")
        
        # Write the report lines out to disk storage
        with open(report_filename, "w", encoding="utf-8") as file:
            file.write("\n".join(report_content))
            
        print(f"📊 [REPORT MODULE] Fresh analytics report saved to: {report_filename}")
        logging.info(f"Weather summary report successfully compiled and saved to disk: {report_filename}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"🚨 Reporting Error: {str(e)}")
        logging.error(f"Reporter module failed during computational extraction: {str(e)}")
        return False

if __name__ == "__main__":
    # Test generation when file runs standalone
    generate_weather_report()