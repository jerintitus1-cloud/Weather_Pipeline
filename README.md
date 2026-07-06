# Production Weather ETL & Analytics Pipeline

An automated data pipeline that extracts live weather configurations from OpenWeatherMap, transforms and validates internal structural data schemas, and loads metrics safely into a normalized SQLite instance.

## 🏗️ System Architecture & Project Structure
* **`config.py`**: Global environmental variables and tracking registers.
* **`database.py`**: SQLite connection pooling and data schema blueprints.
* **`api_client.py`**: Automated internet requests handling web errors.
* **`etl_pipeline.py`**: Core ETL workflow handling data cleaning logic.
* **`scheduler.py`**: Automated job scheduling.
* **`validators.py`**: Data quality checks and strict assertions.
* **`reporter.py`**: Report generation and analytical summaries.
* **`monitor.py`**: System health and performance monitoring.
* **`main.py`**: Master production system orchestrator.
* **`logs/`**: System logs directory.
* **`reports/`**: Generated reports storage directory.

## 🚀 Quick Start Deployment
1. Install project dependencies:
   ```bash
   pip3 install -r requirements.txt