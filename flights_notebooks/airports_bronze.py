# Databricks notebook source
# MAGIC %md
# MAGIC # airports.csv

# COMMAND ----------

df_airports = spark.read.format("csv") \
    .option("header", "true") \
    .schema(spark.table("air_traffic_bronze.airports").schema) \
    .load("/Volumes/workspace/air_traffic_db/air_traffic_volume/airports.csv")

df_airports.createOrReplaceTempView("stg_airports")

spark.sql("""
MERGE INTO air_traffic_bronze.airports AS target
USING stg_airports AS source
ON target.IATA_CODE = source.IATA_CODE
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
""")
