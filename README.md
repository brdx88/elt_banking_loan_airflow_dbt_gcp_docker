# Bank Loan ETL Pipeline with Airflow, dbt, and BigQuery

## 1) Why?
Modern financial institutions generate huge amounts of data from multiple operational systems from loan applications to customer payments. Without automation, preparing this data for analytics is time-consuming, error-prone, and limits scalability.

This project demonstrates how to build a modular, scalable, and production-grade ELT pipeline for banking loan data using Airflow, dbt, and BigQuery, all running inside Docker.

It reflects how real-world data engineering systems orchestrate and transform raw data into analytics-ready insights.

## 2) How it Works?
The pipeline follows the ELT (Extract → Load → Transform) pattern and a Medallion Architecture (Bronze → Silver → Gold):
1) Extract
    - Raw loan, customer, and payment data (JSON/CSV) is sourced from local or POS systems.
    - Airflow uploads these files into Google Cloud Storage (GCS) as a staging area.
2) Load
    - Airflow loads data from GCS into BigQuery Bronze tables for raw storage.
    - Each dataset (loans, customers, payments) is loaded independently.
3) Transform
    - dbt models clean, standardize, and enrich the data:
        - stg_ models: cleaning and standardizing fields
        - int_ models: joining and deriving business logic
        - mart_ models: aggregating and shaping for analytics
    - Transformed data is stored in Silver and Gold BigQuery layers.

5) Validation & Notification
    - Airflow validates data completeness and triggers notifications (e.g., Slack or email) upon success/failure.

## 3) Problem Addressed
Financial data pipelines often face:

- Manual report preparation each week.
- Inconsistent schema and missing values.
- No automation for multi-table updates.
- Lack of visibility and traceability in transformations.

## 4) Solution
This pipeline solves those issues by:
- Automating the full workflow from raw CSVs to analytics-ready tables.
- Using Airflow for orchestration, ensuring reproducibility and scheduling.
- Using dbt for modular transformations and documentation.
- Using BigQuery for scalable, serverless data warehousing.
- Containerizing with Docker for portability and consistency.

## 5) Dependencies & Setup Instructions
### Dependencies:
- Docker Desktop
- Astronomer CLI (Astro)
- Python 3.10+
- dbt-core
- Google Cloud SDK

### Setup Instructions:
    
1) Clone this repository
    ``` bash
    git clone https://github.com/<your-username>/bank-loan-etl-pipeline.git
    cd bank-loan-etl-pipeline
    ```

2) Set up environment variables
Create a `.env` file:
    ```bash
    GCS_BUCKET=bucket_name
    BQ_DATASET=gcpdataset_bronze
    BQ_SILVER_DATASET=gcpdataset_silver
    BQ_GOLD_DATASET=gcpdataset_gold
    GOOGLE_APPLICATION_CREDENTIALS=/usr/local/airflow/include/keys/gcpkey.json
    ```

3) Start Airflow in Docker
    ```bash
    astro dev start
    ```

4) Run dbt locally
    ```bash
    dbt debug
    dbt build -s +model_name
    ```

5) Trigger the Airflow DAG
   - Access the Airflow UI at `http://localhost:8080`
   - Run the DAG: `bank_loan_etl_dag`

## 6) Folder Structure
```bash
bank-loan-etl-pipeline
├── .astro/
├── dags/
│   └── bank_loan_etl_dag.py
├── include/
│   ├── data/                     # Raw CSV/JSON files
│   ├── dbt_projects/                     # GCP Service Account JSON
|       └──models/
│           ├── int/              # Intermediate models
│           ├── mart/             # Final models (Gold)
│           ├── src/              # Source models (Bronze)
|           └── stg/              # Staging models (Silver)
│   └── scripts/                  # Python helper functions                  
├── .dockerignore
├── .env
├── Dockerfile
├── requirements.txt
├── profiles.yml
├── packages.txt
└── README.md
```

## 7) Notes
- This project is intended for educational and portfolio purposes.
- Credentials and environment variables are dummy; replace them with your actual GCP credentials for production.
- You can easily extend this pipeline to include:
    - Data quality checks (using Great Expectations or dbt tests)
    - Alerts via Slack/Email
    - Incremental dbt models for large datasets
 
## 8) Conclusions
This project demonstrates how to:
- Build a containerized ELT pipeline using Airflow, dbt, and BigQuery.
- Apply data engineering best practices like modularity, orchestration, and medallion layering.
- Turn raw, unstructured data into trustworthy analytics assets — ready for BI dashboards or machine learning workflows.
- **Outcome:** a fully automated, reproducible, and scalable data pipeline; ready for enterprise-grade workloads.

STEPS
=======

1. setup the astro directory using `astro dev init`. but first open Terminal using Ubuntu, command `cd /mnt/c/Users/....`.
2. add BigQuery connection into Airflow UI (Admin - Connection); store the key into `include` folder.
3. setup the dbt config, put the yaml file into `include` folder.
4. test the BigQuery and dbt connection.
5. run the mockup dag using simple command or data.
6. change into real data
7. try to make dbt run on specific model; add src yaml also.
8. setup the dbt projects: including the models and the yaml.
9. rerun.
