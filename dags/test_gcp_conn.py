from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.hooks.base import BaseHook
from datetime import datetime

def test_gcp_connection():
    conn = BaseHook.get_connection("gcp_bigquery")
    print("Connection Extra:", conn.extra_dejson)

with DAG(
    "test_gcp_conn",
    start_date=datetime(2023, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    test_task = PythonOperator(
        task_id="test_gcp_connection",
        python_callable=test_gcp_connection,
    )
