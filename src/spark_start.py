"""Etap 2: pierwszy skrypt w PySpark - wczytuje surowe pomiary z data/raw."""
import os
import sys
from pathlib import Path

from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window 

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

# pomiary.printSchema()
# pomiary.show(5, truncate=False)
# print("Liczba wierszy:", pomiary.count())

wynik = (
    pomiary                                    # FROM pomiary
    .filter(F.col("wartosc") > 50)             # WHERE
    .groupBy("stacja")                         # GROUP BY
    .agg(F.max("wartosc").alias("maksimum"))   # MAX(...) AS maksimum
)
# wynik.show(truncate=False)                     # wypisz na ekran

def zad1():
    wynik_zad1 = (
        pomiary
        .withColumn("wskaznik", F.split("stanowisko", "-")[1])
        .groupBy("stacja", "wskaznik")
        .agg(F.count("*").alias("Liczba wierszy"),
                F.min("czas").alias("Min czas"),
                F.max("czas").alias("Max czas"),
                F.round(F.avg("wartosc"),1).alias("srednia"))
    )
    print("ZADANIE 1")
    wynik_zad1.show(truncate=False)

def zad2():
    ogolne_zad2 = (
        pomiary
        .withColumn("dzien", F.to_date("czas"))
        .withColumn("wskaznik", F.split("stanowisko", "-")[1])
        .filter(F.col("wskaznik") == "PM10")
        .groupBy("stacja", "dzien")
        .agg(F.count("*").alias("Liczba pomiarow"),
            F.avg("wartosc").alias("srednia"))
        .filter(F.col("srednia") > 50)
    )
    wisniowa_zad2 = ogolne_zad2.filter((F.col("stacja").contains("Wiśniowa")) & (F.col("Liczba pomiarow") >= 18))
    conrada_zad2 = ogolne_zad2.filter(F.col("stacja").contains("Conrada"))

    wynik_zad2_1 = wisniowa_zad2.union(conrada_zad2).orderBy(F.col("srednia").desc()).withColumn("srednia", F.round("srednia",1))
    print("ZAD2_1")
    wynik_zad2_1.show(30, truncate = False)
    print(wynik_zad2_1.count())

    wynik_zad2_2 = ogolne_zad2.filter(F.col("stacja").contains("Conrada") | (F.col("Liczba pomiarow") >= 18))
    wynik_zad2_2 = wynik_zad2_2.orderBy(F.col("srednia").desc()).withColumn("srednia", F.round("srednia",1))
    print("ZAD2_2")
    wynik_zad2_2.show(30, truncate = False)
    print(wynik_zad2_2.count())

# print("Surowe dane pogody")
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
# pogoda.show(5, truncate=False)
# print(pogoda.count())

# print("Pomiary z pogoda")
polaczone = pomiary.join(pogoda, on= "czas", how="inner")
# polaczone.show(5, truncate=False)
# print(polaczone.count())

def zad3():
    print("ZADANIE 3")
    wynik_zad3 = (
        polaczone
        .withColumn("wskaznik", F.split("stanowisko", "-")[1])
        .filter(F.col("wskaznik") == "PM2.5")
        .withColumn("predkosc_wiatru",
                    F.when(F.col("wiatr") < 5, "1: <5")
                    .when(F.col("wiatr") < 10, "2: 5-10")
                    .when(F.col("wiatr") < 20, "3: 10-20")
                    .when(F.col("wiatr") >= 20, "4: >=20")
                    .otherwise("Wrong data"))
        .groupBy("predkosc_wiatru")
        .agg(
            F.count("*").alias("liczba_pomiarow"),
            F.avg("wartosc").alias("srednia")
        )
        .withColumn("srednia", F.round("srednia",1))
        .orderBy("predkosc_wiatru")
    )
    wynik_zad3.show(truncate=False)

def zad4():
    print("ZADANIE 4")
    wynik_zad4 = (
        polaczone
        .withColumn("miesiac", F.substring("czas", 1, 7))
        .withColumn("przedzial_temperatury",
                    F.when(F.col("temperatura") < 5, "1: <5")
                    .when(F.col("temperatura") >= 5, "2: >=5")
                    .otherwise("Wrong data"))
        .withColumn("wskaznik", F.split("stanowisko", "-")[1])
        .filter(F.col("wskaznik") == "PM2.5")
        .groupBy("miesiac", "przedzial_temperatury")
        .agg(F.avg("wartosc").alias("srednia"))
        .withColumn("srednia", F.round("srednia",1))
        .orderBy("miesiac","przedzial_temperatury")
    )
    wynik_zad4.show(truncate=False)

def zad5():
    print("ZADANIE 5")
    okno_5 = Window.partitionBy("stacja", F.substring("dzien",1,7)).orderBy(F.col("srednia").desc())
    wynik_zad5 = (
        pomiary
        .withColumn("dzien", F.substring("czas",1,10))
        .filter(F.split("stanowisko","-")[1] == "PM2.5")
        .groupBy("stacja", "dzien")
        .agg(F.avg("wartosc").alias("srednia"))
        .withColumn("ranking", F.row_number().over(okno_5))
        .filter(F.col("ranking") <= 3)
        .orderBy("stacja", F.substring("dzien",1,7), "ranking")
        .withColumn("srednia", F.round("srednia",1))
    )
    wynik_zad5.show(80, truncate=False)
    print(wynik_zad5.count())

def zad6():
    print("ZADANIE 6")
    okno_6 = Window.partitionBy("stacja").orderBy("czas").rowsBetween(-23,0)
    okno_6h = Window.partitionBy("stacja").orderBy(F.unix_timestamp("czas")).rangeBetween(-23*3600, 0)

    wynik_zad6 = (
        pomiary
        .withColumn("wskaznik",F.split("stanowisko","-")[1])
        .filter((F.col("wskaznik") == "PM10") & F.col("stacja").contains("Wiśniowa"))
        .withColumn("srednia",F.avg("wartosc").over(okno_6))
        .withColumn("srednia_godzinna",F.avg("wartosc").over(okno_6h))
        .orderBy("stacja", "czas")
        .withColumn("srednia", F.round("srednia", 1))
        .withColumn("srednia_godzinna", F.round("srednia_godzinna", 1))
    )
    wynik_zad6.show(truncate=False)
    print(wynik_zad6.count())

zadania = {
    "zad1": zad1,
    "zad2": zad2,
    "zad3": zad3,
    "zad4": zad4,
    "zad5": zad5,
    "zad6": zad6
}

if len(sys.argv) < 2 or sys.argv[1] not in zadania:
    print("Podaj zadanie po spacji:", ", ".join(zadania))
else:
    nazwa = sys.argv[1]
    funkcja = zadania[nazwa]
    funkcja()
spark.stop()
