# Databricks notebook source
# MAGIC %md
# MAGIC # AGREGATY

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE air_traffic_gold.fact_flights_stats AS
# MAGIC SELECT
# MAGIC     f.year,
# MAGIC     f.month,
# MAGIC     a.airline_id,
# MAGIC     a.airline,
# MAGIC
# MAGIC     COUNT(*) AS total_flights,
# MAGIC
# MAGIC     -- podstawowe srednie
# MAGIC     AVG(f.departure_delay) AS avg_departure_delay,
# MAGIC     AVG(f.arrival_delay) AS avg_arrival_delay,
# MAGIC     AVG(f.air_time) AS avg_air_time,
# MAGIC     AVG(f.distance) AS avg_distance,
# MAGIC
# MAGIC     -- Mediany
# MAGIC     percentile_approx(f.departure_delay, 0.5) AS median_departure_delay,
# MAGIC     percentile_approx(f.arrival_delay, 0.5) AS median_arrival_delay,
# MAGIC
# MAGIC     
# MAGIC     percentile_approx(f.departure_delay, 0.9) AS p90_departure_delay,
# MAGIC     percentile_approx(f.arrival_delay, 0.9) AS p90_arrival_delay,
# MAGIC
# MAGIC     -- Min / Max
# MAGIC     MIN(f.departure_delay) AS min_departure_delay,
# MAGIC     MAX(f.departure_delay) AS max_departure_delay,
# MAGIC     MIN(f.arrival_delay) AS min_arrival_delay,
# MAGIC     MAX(f.arrival_delay) AS max_arrival_delay,
# MAGIC
# MAGIC     
# MAGIC     SUM(f.cancelled) AS total_cancelled,
# MAGIC     SUM(f.diverted) AS total_diverted,
# MAGIC     SUM(f.cancelled) / COUNT(*) AS cancellation_rate,
# MAGIC     SUM(f.diverted) / COUNT(*) AS diversion_rate
# MAGIC
# MAGIC FROM air_traffic_gold.fact_flights f
# MAGIC
# MAGIC LEFT JOIN air_traffic_silver.dim_airline_silver a
# MAGIC     ON f.airline_id = a.airline_id
# MAGIC    AND a.is_current = 1
# MAGIC
# MAGIC GROUP BY
# MAGIC     f.year,
# MAGIC     f.month,
# MAGIC     a.airline_id,
# MAGIC     a.airline
# MAGIC ORDER BY
# MAGIC     year,
# MAGIC     month,
# MAGIC     airline_id;
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Widok analityczny

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW air_traffic_gold.vw_avg_delays AS
# MAGIC SELECT
# MAGIC     airline,
# MAGIC     month,
# MAGIC     AVG(departure_delay) AS avg_dep_delay,
# MAGIC     AVG(arrival_delay) AS avg_arr_delay
# MAGIC FROM air_traffic_gold.fact_flights f
# MAGIC JOIN air_traffic_silver.dim_airline_silver a
# MAGIC     ON f.airline_id = a.airline_id
# MAGIC GROUP BY airline, month;
# MAGIC

# COMMAND ----------

# MAGIC %md
# MAGIC # Wizualizacje 

# COMMAND ----------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Pobranie danych z tabeli faktów
df_fact = spark.table("air_traffic_gold.fact_flights")

# Konwersja do Pandas 
df = df_fact.select(
    "YEAR", "MONTH", "DAY",
    "DEPARTURE_DELAY", "ARRIVAL_DELAY",
    "AIRLINE_DELAY", "WEATHER_DELAY"
).toPandas()

#Średnia opóźnienia odlotu w poszczególnych miesiącach
plt.figure(figsize=(10,5))
sns.barplot(data=df.groupby("MONTH")["DEPARTURE_DELAY"].mean().reset_index(), x="MONTH", y="DEPARTURE_DELAY", palette="Blues_d")
plt.title("Średnie opóźnienie odlotów w miesiącach")
plt.xlabel("Miesiąc")
plt.ylabel("Średnie opóźnienie (min)")
plt.show()

#Porównanie typów opóźnień
delay_types = df[["AIRLINE_DELAY", "WEATHER_DELAY"]].mean()
plt.figure(figsize=(6,4))
delay_types.plot(kind="bar", color=["orange", "skyblue"])
plt.title("Średnie opóźnienia według przyczyny")
plt.ylabel("Średnie opóźnienie (min)")
plt.show()

#Rozkład opóźnień odlotów
plt.figure(figsize=(10,5))
sns.histplot(df["DEPARTURE_DELAY"], bins=50, kde=True, color="green")
plt.title("Rozkład opóźnień odlotów")
plt.xlabel("Opóźnienie odlotu (min)")
plt.ylabel("Liczba lotów")
plt.show()
