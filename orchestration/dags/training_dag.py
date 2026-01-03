from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'van-rakshak',
    'start_date': datetime(2023, 1, 1),
}

def train_tree_model():
    print("Retraining Tree-Counter model with new annotated data...")
    # Logic to trigger training script in ml-services
    pass

with DAG(
    'model_retraining_dag',
    default_args=default_args,
    description='Monthly model retraining based on new satellite data',
    schedule_interval='@monthly',
    catchup=False,
) as dag:

    retrain_task = PythonOperator(
        task_id='train_tree_model',
        python_callable=train_tree_model,
    )
