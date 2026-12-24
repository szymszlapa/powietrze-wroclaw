# Powietrze i pogoda we Wrocławiu

Projekt do nauki inżynierii danych. Pytanie: jak pogoda wpływa na smog?

## Dane
- [GIOŚ](https://powietrze.gios.gov.pl/pjp/content/api) - pomiary godzinowe PM10, PM2.5, NO2
- [Open-Meteo](https://open-meteo.com/) - pogoda historyczna

## Etapy
- [x] 0. Start: repozytorium i GitHub
- [x] 1. SQL
- [ ] 2. Spark / PySpark lokalnie
- [ ] 3. Databricks, Delta Lake
- [ ] 4. Microsoft Fabric
- [ ] 5. Azure
- [ ] 6. Scala

## Uruchomienie
    python src/pobierz.py    # ok. 1 h z powodu limitu zapytań GIOŚ
    python src/zaladuj.py
    python src/sql.py sql/zad1.sql

Wymaga Pythona 3.11+ i pakietu `certifi`.
