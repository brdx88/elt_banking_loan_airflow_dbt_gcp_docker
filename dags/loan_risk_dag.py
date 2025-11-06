# dags/loan_risk_dag.py
from airflow.decorators import dag, task
from airflow.utils.trigger_rule import TriggerRule
from datetime import datetime, timedelta
import os
import subprocess

from include.scripts.test_test_extract_loans import extract_loans
from include.scripts.upload_to_gcs import upload_to_gcs
from include.scripts.tests_load_to_bigquery import load_gcs_to_bq
from include.scripts.validate_data import validate_data

PROJECT_ID = os.getenv("GCP_PROJECT_ID")
DBT_PROJECT_DIR = os.getenv("DBT_PROJECT_DIR")
DBT_PROFILES_DIR = os.getenv("DBT_PROFILES_DIR")
GCS_BUCKET = os.getenv("GCS_BUCKET")
BQ_DATASET = os.getenv("BQ_DATASET")
BQ_STAGING_TABLE = os.getenv("BQ_STAGING_TABLE")

@dag(
    dag_id="loan_risk_pipeline",
    description="Daily ETL + dbt pipeline for detecting loan risk in banking data",
    schedule="@daily",
    start_date=datetime.now() - timedelta(days=1),
    catchup=False,
    tags=["banking", "etl", "dbt", "gcp", "bigquery", "loan_risk"],
)
def loan_risk_pipeline():

    @task()
    def extract_task():
        # writes NDJSON
        output_path = "/usr/local/airflow/include/scripts/raw_loans.ndjson"
        return extract_loans(output_path)

    @task()
    def upload_task(file_path: str):
        gcs_uri = upload_to_gcs(file_path, GCS_BUCKET)
        return gcs_uri

    @task()
    def load_bq_task(gcs_uri: str):
        table_ref = load_gcs_to_bq(gcs_uri, dataset_id=BQ_DATASET, table_id=BQ_STAGING_TABLE, project_id=PROJECT_ID)
        return table_ref

    @task()
    def run_dbt_models():
        print("Running dbt transformations...")
        result = subprocess.run(
            ["dbt", "run", "--project-dir", DBT_PROJECT_DIR, "--profiles-dir", DBT_PROFILES_DIR],
            capture_output=True, text=True
        )
        print(result.stdout)
        if result.returncode != 0:
            print(result.stderr)
            raise Exception("dbt run failed")
        return "dbt_success"

    @task()
    def validation_task():
        # you can implement more strict checks here using BigQuery queries
        validate_data()
        return "validation_success"

    @task(trigger_rule=TriggerRule.ALL_SUCCESS)
    def notify_success():
        print("✅ Loan Risk Pipeline completed successfully!")

    @task(trigger_rule=TriggerRule.ONE_FAILED)
    def notify_failure():
        print("❌ Loan Risk Pipeline failed. Please check logs or rerun manually.")

    extracted = extract_task()
    gcs_uri = upload_task(extracted)
    bq_table = load_bq_task(gcs_uri)
    dbt_run = run_dbt_models()
    validation = validation_task()

    # ensure dbt runs after BQ load, then validate
    bq_table >> dbt_run >> validation
    validation >> [notify_success(), notify_failure()]

loan_risk_pipeline()
