# Powietrze i pogoda we Wrocławiu

Projekt do nauki inżynierii danych. Pytanie: jak pogoda wpływa na smog?

## Dane
- [GIOŚ](https://powietrze.gios.gov.pl/pjp/content/api) - pomiary godzinowe PM10, PM2.5, NO2
- [Open-Meteo](https://open-meteo.com/) - pogoda historyczna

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
