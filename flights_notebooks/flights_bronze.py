# Databricks notebook source
# MAGIC %md
# MAGIC # flights.csv

# COMMAND ----------

df_flights = spark.read.format("csv") \
    .option("header", "true") \
    .schema(spark.table("air_traffic_bronze.flights").schema) \
    .load("/Volumes/workspace/air_traffic_db/air_traffic_volume/flights.csv")

df_flights.createOrReplaceTempView("stg_flights")

spark.sql("""
MERGE INTO air_traffic_bronze.flights AS target
USING stg_flights AS source
ON  target.YEAR = source.YEAR
    AND target.MONTH = source.MONTH
    AND target.DAY = source.DAY
    AND target.AIRLINE = source.AIRLINE
    AND target.FLIGHT_NUMBER = source.FLIGHT_NUMBER
    AND target.ORIGIN_AIRPORT = source.ORIGIN_AIRPORT
    AND target.DESTINATION_AIRPORT = source.DESTINATION_AIRPORT
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *
""")
