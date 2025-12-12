# Databricks notebook source
# MAGIC %md
# MAGIC # dim_airline_silver

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW stg_airlines_silver AS
# MAGIC SELECT
# MAGIC     iata_code,
# MAGIC     airline,
# MAGIC     current_date() AS valid_from
# MAGIC FROM air_traffic_bronze.airlines;
# MAGIC
# MAGIC
# MAGIC -- MERGE SCD2
# MAGIC MERGE INTO air_traffic_silver.dim_airline_silver AS target
# MAGIC USING stg_airlines_silver AS source
# MAGIC ON target.iata_code = source.iata_code
# MAGIC    AND target.is_current = 1
# MAGIC
# MAGIC --Zamykamy starą wersję, jeśli dane się zmieniły
# MAGIC WHEN MATCHED AND target.airline <> source.airline THEN
# MAGIC   UPDATE SET
# MAGIC       target.valid_to = current_date(),
# MAGIC       target.is_current = 0
# MAGIC
# MAGIC --Tworzymy nową wersję, jeśli nie ma bieżącej
# MAGIC WHEN NOT MATCHED THEN
# MAGIC   INSERT (
# MAGIC       airline_id, iata_code, airline,
# MAGIC       valid_from, valid_to, is_current
# MAGIC   ) VALUES (
# MAGIC       monotonically_increasing_id(),
# MAGIC       source.iata_code,
# MAGIC       source.airline,
# MAGIC       source.valid_from,
# MAGIC       NULL,
# MAGIC       1
# MAGIC   );