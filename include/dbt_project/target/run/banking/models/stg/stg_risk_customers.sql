

  create or replace view `serious-music-469407-f1`.`banking_silver`.`stg_risk_customers`
  OPTIONS()
  as WITH customers AS (
    SELECT
        CAST(region as STRING) as region,
        CAST(age as INTEGER) as age,
        CAST(name as STRING) as name,
        CAST(income as FLOAT64) as income,
        CAST(customer_id as STRING) as customer_id
    FROM `serious-music-469407-f1`.`banking_bronze`.`risk_customers_raw`
)

SELECT * FROM customers;

