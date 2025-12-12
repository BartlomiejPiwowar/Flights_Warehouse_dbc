# Databricks notebook source
# MAGIC %md
# MAGIC # airlines.csv

# COMMAND ----------

df_airlines = spark.read.format("csv") \
    .option("header", "true") \
    .schema(spark.table("air_traffic_bronze.airlines").schema) \
    .load("/Volumes/workspace/air_traffic_db/air_traffic_volume/airlines.csv")

df_airlines.createOrReplaceTempView("stg_airlines")

spark.sql("""
MERGE INTO air_traffic_bronze.airlines AS target
USING stg_airlines AS source
ON target.IATA_CODE = source.IATA_CODE
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
""")
