# Databricks notebook source
# MAGIC %sql
# MAGIC INSERT INTO air_traffic_gold.fact_flights (
# MAGIC     year,
# MAGIC     month,
# MAGIC     day,
# MAGIC     time_id,
# MAGIC     airline_id,
# MAGIC     origin_airport_id,
# MAGIC     destination_airport_id,
# MAGIC     flight_id,
# MAGIC     departure_delay,
# MAGIC     arrival_delay,
# MAGIC     air_system_delay,
# MAGIC     security_delay,
# MAGIC     airline_delay,
# MAGIC     late_aircraft_delay,
# MAGIC     weather_delay,
# MAGIC     distance,
# MAGIC     air_time,
# MAGIC     elapsed_time,
# MAGIC     cancelled,
# MAGIC     diverted
# MAGIC )
# MAGIC SELECT
# MAGIC     f.YEAR,
# MAGIC     f.MONTH,
# MAGIC     f.DAY,
# MAGIC
# MAGIC     dt.time_id,
# MAGIC     da.airline_id,
# MAGIC     dor.airport_id AS origin_airport_id,
# MAGIC     dd.airport_id AS destination_airport_id,
# MAGIC     df.flight_id,
# MAGIC
# MAGIC     f.DEPARTURE_DELAY,
# MAGIC     f.ARRIVAL_DELAY,
# MAGIC     f.AIR_SYSTEM_DELAY,
# MAGIC     f.SECURITY_DELAY,
# MAGIC     f.AIRLINE_DELAY,
# MAGIC     f.LATE_AIRCRAFT_DELAY,
# MAGIC     f.WEATHER_DELAY,
# MAGIC     f.DISTANCE,
# MAGIC     f.AIR_TIME,
# MAGIC     f.ELAPSED_TIME,
# MAGIC     f.CANCELLED,
# MAGIC     f.DIVERTED
# MAGIC
# MAGIC FROM air_traffic_bronze.flights f
# MAGIC
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_time_silver dt
# MAGIC     ON dt.time_id = (f.YEAR * 10000 + f.MONTH * 100 + f.DAY)
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_airline_silver da
# MAGIC     ON da.iata_code = f.AIRLINE
# MAGIC    AND da.is_current = 1
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_airport_silver dor
# MAGIC     ON dor.iata_code = f.ORIGIN_AIRPORT
# MAGIC    AND dor.is_current = 1
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_airport_silver dd
# MAGIC     ON dd.iata_code = f.DESTINATION_AIRPORT
# MAGIC    AND dd.is_current = 1
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_flight_silver df
# MAGIC     ON f.YEAR = df.YEAR
# MAGIC     AND f.MONTH = df.MONTH
# MAGIC     AND f.DAY = df.DAY
# MAGIC     AND f.AIRLINE = df.AIRLINE
# MAGIC     AND f.FLIGHT_NUMBER = df.FLIGHT_NUMBER
# MAGIC     AND f.ORIGIN_AIRPORT = df.ORIGIN_AIRPORT
# MAGIC     AND f.DESTINATION_AIRPORT = df.DESTINATION_AIRPORT;
# MAGIC