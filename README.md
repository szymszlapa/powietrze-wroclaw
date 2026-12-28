# Powietrze i pogoda we Wrocławiu

Projekt do nauki inżynierii danych w Pythonie, SQL i PySparku. Pytanie: jak pogoda wpływa na smog?

## Wnioski
Dane godzinowe z dwóch stacji, od 1 grudnia 2025 do 30 listopada 2026.

- **Im silniejszy wiatr, tym mniej smogu.** Przy wietrze poniżej 5 km/h średnie PM2.5 wynosi 22,2 µg/m³, a od 20 km/h już tylko 9,4. W samych miesiącach zimowych (grudzień-luty) różnica jest jeszcze większa: 36,5 i 10,7.
- **Smog to głównie problem zimna.** Poniżej 5°C średnie PM2.5 wynosi 29,5 µg/m³, a w cieplejszych godzinach 13,6. Najgorszy miesiąc to styczeń (36,0), najlepsze to sierpień i wrzesień (10,4).
- **Najgorszy dzień to 8 stycznia 2026**: średnio 81,3 µg/m³ PM2.5 na stacji wyb. Conrada-Korzeniowskiego.
- **PM10 przekroczyło 50 µg/m³ w 23 z 346 dni z pomiarem** na tej samej stacji, prawie zawsze od grudnia do marca.

```mermaid
xychart-beta
    title "Średnie PM2.5 a prędkość wiatru"
    x-axis "wiatr, km/h" ["do 5", "5-10", "10-20", "od 20"]
    y-axis "PM2.5, µg/m³" 0 --> 25
    bar [22.2, 20.8, 17.0, 9.4]
```

To zależności, a nie dowód przyczyny: na smog wpływa też np. ogrzewanie domów.

## Dane
- [GIOŚ](https://powietrze.gios.gov.pl/pjp/content/api) - pomiary godzinowe PM10, PM2.5, NO2
- [Open-Meteo](https://open-meteo.com/) - pogoda historyczna

## Zadania
Każde rozwiązane dwa razy: w SQL (`sql/`) i w PySparku (`src/spark_start.py`).

1. Podsumowanie pomiarów dla każdej stacji i wskaźnika
2. Dni, w których średnie PM10 przekroczyło 50 µg/m³
3. PM2.5 w zależności od siły wiatru
4. PM2.5 w każdym miesiącu, osobno poniżej i od 5°C
5. Trzy najgorsze dni każdego miesiąca
6. Średnia krocząca PM10 z ostatnich 24 godzin

## Etapy
- [x] 0. Start: repozytorium i GitHub
- [x] 1. SQL
- [x] 2. Spark / PySpark lokalnie
- [ ] 3. Databricks, Delta Lake
- [ ] 4. Microsoft Fabric
- [ ] 5. Azure
- [ ] 6. Scala

## Uruchomienie
    python src/pobierz.py    # ok. 1 h z powodu limitu zapytań GIOŚ
    python src/zaladuj.py
    python src/sql.py sql/zad1.sql
    python src/do_parquet.py          # JSON -> Parquet, wystarczy raz
    python src/spark_start.py zad1    # zadania od zad1 do zad6

Wymaga Pythona 3.11+, Javy 17+ oraz pakietów `certifi` i `pyspark`.
