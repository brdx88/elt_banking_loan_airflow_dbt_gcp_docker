from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator  # update import
from datetime import datetime

with DAG(
    dag_id='dbt_local_run',
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
) as dag:

    run_dbt = BashOperator(
        task_id='run_dbt_build',
        bash_command=(
            'cd /usr/local/airflow/include/dbt_project && '
            'dbt build --profiles-dir .'
        )
    )

    run_dbt
