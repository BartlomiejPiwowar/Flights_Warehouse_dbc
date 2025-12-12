# Databricks notebook source
# MAGIC %md
# MAGIC # dim_airport_silver

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW stg_airports_silver AS
# MAGIC SELECT
# MAGIC     iata_code,
# MAGIC     airport,
# MAGIC     city,
# MAGIC     state,
# MAGIC     country,
# MAGIC     latitude,
# MAGIC     longitude,
# MAGIC     current_date() AS valid_from
# MAGIC FROM air_traffic_bronze.airports;
# MAGIC
# MAGIC
# MAGIC -- MERGE SCD2
# MAGIC MERGE INTO air_traffic_silver.dim_airport_silver AS target
# MAGIC USING stg_airports_silver AS source
# MAGIC ON target.iata_code = source.iata_code
# MAGIC    AND target.is_current = 1
# MAGIC
# MAGIC --Zamykamy stary rekord, jeśli dane się zmieniły
# MAGIC WHEN MATCHED AND (
# MAGIC     target.airport <> source.airport OR
# MAGIC     target.city <> source.city OR
# MAGIC     target.state <> source.state OR
# MAGIC     target.country <> source.country OR
# MAGIC     target.latitude <> source.latitude OR
# MAGIC     target.longitude <> source.longitude
# MAGIC ) THEN
# MAGIC   UPDATE SET
# MAGIC       target.valid_to = current_date(),
# MAGIC       target.is_current = 0
# MAGIC
# MAGIC --Tworzymy nowy rekord, jeśli nie ma bieżącej wersji
# MAGIC WHEN NOT MATCHED THEN
# MAGIC   INSERT (
# MAGIC       airport_id, iata_code, airport, city, state, country,
# MAGIC       latitude, longitude, valid_from, valid_to, is_current
# MAGIC   ) VALUES (
# MAGIC       monotonically_increasing_id(),
# MAGIC       source.iata_code,
# MAGIC       source.airport,
# MAGIC       source.city,
# MAGIC       source.state,
# MAGIC       source.country,
# MAGIC       source.latitude,
# MAGIC       source.longitude,
# MAGIC       source.valid_from,
# MAGIC       NULL,
# MAGIC       1
# MAGIC   );