import os
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# Spark ma uzywac tego samego Pythona, ktorym uruchomiono skrypt
os.environ["PYSPARK_PYTHON"] = sys.executable

spark = SparkSession.builder.master("local[*]").appName("powietrze").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# Na Windowsie bez dodatkow Hadoopa nie dziala przeszukiwanie folderu (gwiazdka),
# wiec liste plikow robimy w Pythonie
pliki = [str(p) for p in sorted(Path("data/raw").glob("pomiary_*.json"))]
surowe = spark.read.option("multiLine", True).json(pliki)

# w kazdym pliku pomiary siedza w liscie - explode robi z kazdego elementu osobny wiersz
pomiary = (
    surowe
    .select(F.explode("`Lista archiwalnych wyników pomiarów`").alias("p"))
    .select(
        F.col("p.`Nazwa stacji`").alias("stacja"),
        F.col("p.`Kod stanowiska`").alias("stanowisko"),
        F.col("p.Data").alias("czas"),
        F.col("p.`Wartość`").alias("wartosc"),
    )
)

pogoda_surowa = spark.read.option("multiLine", True).json("data/raw/pogoda.json")
# pogoda_surowa.printSchema()

# print("Ustrukturyzowana pogoda")
pogoda = (
    pogoda_surowa
    .select(F.explode(F.arrays_zip("hourly.time", "hourly.temperature_2m","hourly.wind_speed_10m")).alias("p"))
    .select(
        F.col("p.time").alias("czas"),
        F.col("p.temperature_2m").alias("temperatura"),
        F.col("p.wind_speed_10m").alias("wiatr")
    )
    .withColumn("czas", F.concat(F.regexp_replace("czas", "T", " "), F.lit(":00")))
)


pomiary.write.mode("overwrite").parquet("data/parquet/pomiary")
pogoda.write.mode("overwrite").parquet("data/parquet/pogoda")

print("Pomiary:", pomiary.count())
print("Pogoda:", pogoda.count())

spark.stop()