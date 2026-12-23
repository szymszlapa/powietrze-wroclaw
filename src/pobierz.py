"""Etap 1: pobiera surowe dane (JSON) z API GIOŚ i Open-Meteo do data/raw.

Surowych danych nie zmieniamy - to przyszla warstwa "bronze".
Skrypt mozna przerwac i uruchomic ponownie: pobrane juz pliki pomija.
"""
import json
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

import certifi  # aktualny zestaw certyfikatow; magazyn Windows bywa przeterminowany

RAW = Path(__file__).resolve().parent.parent / "data" / "raw"
GIOS = "https://api.gios.gov.pl/pjp-api/v1/rest"
OD, DO = "2025-12-01", "2026-11-30"
STACJE = {129: "Al. Wisniowa", 117: "wyb. Conrada-Korzeniowskiego"}
WSKAZNIKI = {"PM10", "PM2.5", "NO2"}
SSL = ssl.create_default_context(cafile=certifi.where())


def get(url):
    for proba in range(1, 6):
        try:
            with urllib.request.urlopen(url, timeout=60, context=SSL) as r:
                return json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"  blad ({e}), proba {proba}/5 - czekam 60 s", flush=True)
            time.sleep(60)
    raise SystemExit(f"Nie udalo sie pobrac: {url}")


def lista(odpowiedz):
    """GIOŚ trzyma dane pod kluczem z polska nazwa - bierzemy jedyna liste."""
    return next(v for v in odpowiedz.values() if isinstance(v, list))


def zapisz(nazwa, dane):
    (RAW / nazwa).write_text(json.dumps(dane, ensure_ascii=False), encoding="utf-8")


def pogoda():
    # Etc/GMT-1 to stale UTC+1 (CET), czyli ten sam czas co w archiwum GIOŚ
    url = (
        "https://archive-api.open-meteo.com/v1/archive?latitude=51.11&longitude=17.03"
        f"&start_date={OD}&end_date={DO}&timezone=Etc%2FGMT-1"
        "&hourly=temperature_2m,wind_speed_10m,precipitation,relative_humidity_2m"
    )
    zapisz("pogoda.json", get(url))
    print("pogoda: OK", flush=True)


def pomiary():
    for stacja, nazwa in STACJE.items():
        for s in lista(get(f"{GIOS}/station/sensors/{stacja}")):
            kod = s["Wskaźnik - kod"]
            if kod not in WSKAZNIKI:
                continue
            sensor = s["Identyfikator stanowiska"]
            strona, stron = 0, 1
            while strona < stron:
                plik = f"pomiary_{stacja}_{kod}_{strona:03}.json"
                if (RAW / plik).exists():
                    stron = json.loads((RAW / plik).read_text(encoding="utf-8"))["totalPages"]
                else:
                    time.sleep(31)  # archiwum ma limit ok. 2 zapytan na minute
                    d = get(
                        f"{GIOS}/archivalData/getDataBySensor/{sensor}"
                        f"?dateFrom={OD}%2000:00&dateTo={DO}%2023:00&size=500&page={strona}"
                    )
                    zapisz(plik, d)
                    stron = d["totalPages"]
                    print(f"{nazwa} {kod}: strona {strona + 1}/{stron}", flush=True)
                strona += 1


if __name__ == "__main__":
    RAW.mkdir(parents=True, exist_ok=True)
    pogoda()
    pomiary()
    print("Gotowe.")
