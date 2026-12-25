"""Etap 2: pierwszy skrypt w PySpark - wczytuje surowe pomiary z data/raw."""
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

pomiary.printSchema()
pomiary.show(5, truncate=False)
print("Liczba wierszy:", pomiary.count())

wynik = (
    pomiary                                    # FROM pomiary
    .filter(F.col("wartosc") > 50)             # WHERE
    .groupBy("stacja")                         # GROUP BY
    .agg(F.max("wartosc").alias("maksimum"))   # MAX(...) AS maksimum
)
wynik.show(truncate=False)                     # wypisz na ekran

wynik_zad1 = (
    pomiary
    .withColumn("wskaznik", F.split("stanowisko", "-")[1])
    .groupBy("stacja", "wskaznik")
    .agg(F.count("*").alias("Liczba wierszy"),
            F.min("czas").alias("Min czas"),
            F.max("czas").alias("Max czas"),
            F.round(F.avg("wartosc"),1).alias("srednia"))
)
wynik_zad1.show(truncate=False)

wynik_zad2 = (
    pomiary
    .withColumn("dzien", F.to_date("czas"))
    .withColumn("wskaznik", F.split("stanowisko", "-")[1])
    .filter((F.col("wskaznik") == "PM10") & (F.col("stacja").contains("Wiśniowa")))
    .groupBy("stacja", "dzien")
    .agg(F.count("*").alias("Liczba pomiarow"),
         F.round(F.avg("wartosc"),1).alias("srednia"))
    .filter((F.col("Liczba pomiarow") >= 18) & (F.col("srednia") > 50))
    .orderBy(F.col("srednia").desc())
)
wynik_zad2.show(truncate=False)

spark.stop()
