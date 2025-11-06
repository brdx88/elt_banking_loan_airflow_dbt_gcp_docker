

  create or replace view `serious-music-469407-f1`.`banking_bronze`.`example_model`
  OPTIONS()
  as select
  "Hello, Airflow + dbt!" as message,
  current_timestamp() as run_time;

