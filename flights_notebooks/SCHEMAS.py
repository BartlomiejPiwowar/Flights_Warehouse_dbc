# Databricks notebook source
# MAGIC %md
# MAGIC # Baza danych i schematy

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE DATABASE IF NOT EXISTS air_traffic_db;
# MAGIC USE air_traffic_db;
# MAGIC
# MAGIC CREATE SCHEMA IF NOT EXISTS air_traffic_bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS air_traffic_silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS air_traffic_gold;

# COMMAND ----------

# MAGIC %md
# MAGIC # Bronze

# COMMAND ----------

from pyspark.sql.types import (
    StructType, StructField, IntegerType, StringType, DoubleType
)

flights_schema = StructType([
    StructField("YEAR", IntegerType(), True),
    StructField("MONTH", IntegerType(), True),
    StructField("DAY", IntegerType(), True),
    StructField("DAY_OF_WEEK", IntegerType(), True),
    StructField("AIRLINE", StringType(), True),
    StructField("FLIGHT_NUMBER", IntegerType(), True),
    StructField("TAIL_NUMBER", StringType(), True),
    StructField("ORIGIN_AIRPORT", StringType(), True),
    StructField("DESTINATION_AIRPORT", StringType(), True),
    StructField("SCHEDULED_DEPARTURE", IntegerType(), True),
    StructField("DEPARTURE_TIME", IntegerType(), True),
    StructField("DEPARTURE_DELAY", IntegerType(), True),
    StructField("TAXI_OUT", IntegerType(), True),
    StructField("WHEELS_OFF", IntegerType(), True),
    StructField("SCHEDULED_TIME", IntegerType(), True),
    StructField("ELAPSED_TIME", IntegerType(), True),
    StructField("AIR_TIME", IntegerType(), True),
    StructField("DISTANCE", IntegerType(), True),
    StructField("WHEELS_ON", IntegerType(), True),
    StructField("TAXI_IN", IntegerType(), True),
    StructField("SCHEDULED_ARRIVAL", IntegerType(), True),
    StructField("ARRIVAL_TIME", IntegerType(), True),
    StructField("ARRIVAL_DELAY", IntegerType(), True),
    StructField("DIVERTED", IntegerType(), True),
    StructField("CANCELLED", IntegerType(), True),
    StructField("CANCELLATION_REASON", StringType(), True),
    StructField("AIR_SYSTEM_DELAY", IntegerType(), True),
    StructField("SECURITY_DELAY", IntegerType(), True),
    StructField("AIRLINE_DELAY", IntegerType(), True),
    StructField("LATE_AIRCRAFT_DELAY", IntegerType(), True),
    StructField("WEATHER_DELAY", IntegerType(), True),
])



airports_schema = StructType([
    StructField("IATA_CODE", StringType(), True),
    StructField("AIRPORT", StringType(), True),
    StructField("CITY", StringType(), True),
    StructField("STATE", StringType(), True),
    StructField("COUNTRY", StringType(), True),
    StructField("LATITUDE", DoubleType(), True),
    StructField("LONGITUDE", DoubleType(), True),
])



airlines_schema = StructType([
    StructField("IATA_CODE", StringType(), True),
    StructField("AIRLINE", StringType(), True),
])

# COMMAND ----------

# zapisuję puste tabele w schemacie air_traffic_bronze:

spark.createDataFrame([], flights_schema).write.mode("overwrite").saveAsTable("air_traffic_bronze.flights")
spark.createDataFrame([], airlines_schema).write.mode("overwrite").saveAsTable("air_traffic_bronze.airlines")
spark.createDataFrame([], airports_schema).write.mode("overwrite").saveAsTable("air_traffic_bronze.airports")

# COMMAND ----------

# MAGIC %md
# MAGIC # Silver (schematy dla SCD2)

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS air_traffic_silver.dim_airline_silver (
# MAGIC     airline_id BIGINT,
# MAGIC     iata_code STRING,
# MAGIC     airline STRING,
# MAGIC     valid_from DATE,
# MAGIC     valid_to DATE,
# MAGIC     is_current INT
# MAGIC )
# MAGIC USING DELTA;
# MAGIC
# MAGIC
# MAGIC
# MAGIC CREATE TABLE IF NOT EXISTS air_traffic_silver.dim_airport_silver (
# MAGIC     airport_id BIGINT,
# MAGIC     iata_code STRING,
# MAGIC     airport STRING,
# MAGIC     city STRING,
# MAGIC     state STRING,
# MAGIC     country STRING,
# MAGIC     latitude DOUBLE,
# MAGIC     longitude DOUBLE,
# MAGIC     valid_from DATE,
# MAGIC     valid_to DATE,
# MAGIC     is_current INT
# MAGIC )
# MAGIC USING DELTA;
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Gold

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE air_traffic_gold.fact_flights (
# MAGIC     -- Surrogate Key (Primary Key)
# MAGIC     fact_id BIGINT GENERATED ALWAYS AS IDENTITY,
# MAGIC
# MAGIC     -- Date grain
# MAGIC     year INT,
# MAGIC     month INT,
# MAGIC     day INT,
# MAGIC     time_id INT,                      -- FK → dim_time_silver
# MAGIC
# MAGIC     -- Dimensions (FK)
# MAGIC     airline_id BIGINT,                -- FK → dim_airline_silver
# MAGIC     origin_airport_id BIGINT,         -- FK → dim_airport_silver
# MAGIC     destination_airport_id BIGINT,    -- FK → dim_airport_silver
# MAGIC     flight_id BIGINT,                 -- FK → dim_flight_silver
# MAGIC
# MAGIC     -- Fact measures
# MAGIC     departure_delay INT,
# MAGIC     arrival_delay INT,
# MAGIC     air_system_delay INT,
# MAGIC     security_delay INT,
# MAGIC     airline_delay INT,
# MAGIC     late_aircraft_delay INT,
# MAGIC     weather_delay INT,
# MAGIC     distance INT,
# MAGIC     air_time INT,
# MAGIC     elapsed_time INT,
# MAGIC     cancelled INT,
# MAGIC     diverted INT
# MAGIC )
# MAGIC USING DELTA;
# MAGIC