from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import requests

default_args = {
    'owner': 'van-rakshak',
    'depends_on_past': False,
    'start_date': datetime(2023, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def trigger_risk_detection():
    # Call the FastAPI endpoint
    region = {
        "min_lat": 18.5,
        "min_lon": 73.5,
        "max_lat": 19.5,
        "max_lon": 74.5
    }
    response = requests.post("http://ml-api:8001/detect/risk", json=region)
    print(f"Risk Detection Response: {response.json()}")

with DAG(
    'thermal_ingestion_and_risk',
    default_args=default_args,
    description='Fetch thermal data and run risk sentinel',
    schedule_interval=timedelta(hours=6),
    catchup=False,
) as dag:

    t1 = PythonOperator(
        task_id='trigger_risk_detection',
        python_callable=trigger_risk_detection,
    )
