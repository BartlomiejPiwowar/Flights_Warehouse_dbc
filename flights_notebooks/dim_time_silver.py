# Databricks notebook source
# MAGIC %md
# MAGIC # dim_time_silver

# COMMAND ----------

# MAGIC %sql
# MAGIC -- dim_time_silver
# MAGIC CREATE TABLE IF NOT EXISTS air_traffic_silver.dim_time_silver AS SELECT DISTINCT
# MAGIC     (YEAR * 10000 + MONTH * 100 + DAY) AS time_id,
# MAGIC     YEAR,
# MAGIC     MONTH,
# MAGIC     DAY,
# MAGIC     DAY_OF_WEEK
# MAGIC FROM air_traffic_bronze.flights;