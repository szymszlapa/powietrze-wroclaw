"""Laduje surowe JSON-y do bazy SQLite data/powietrze.db (mozna uruchamiac wielokrotnie)."""
import json
import sqlite3
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def czytaj(plik):
    return json.loads(plik.read_text(encoding="utf-8"))


db = sqlite3.connect(DATA / "powietrze.db")
db.executescript("""
DROP TABLE IF EXISTS pomiary;
DROP TABLE IF EXISTS pogoda;
CREATE TABLE pomiary (stacja TEXT, wskaznik TEXT, czas TEXT, wartosc REAL);
CREATE TABLE pogoda (czas TEXT, temperatura REAL, wiatr REAL, opad REAL, wilgotnosc REAL);
""")

for plik in sorted((DATA / "raw").glob("pomiary_*.json")):
    wskaznik = plik.stem.split("_")[2]
    wiersze = next(v for v in czytaj(plik).values() if isinstance(v, list))
    db.executemany(
        "INSERT INTO pomiary VALUES (?, ?, ?, ?)",
        [(w["Nazwa stacji"], wskaznik, w["Data"], w["Wartość"]) for w in wiersze],
    )

h = czytaj(DATA / "raw" / "pogoda.json")["hourly"]
db.executemany(
    "INSERT INTO pogoda VALUES (?, ?, ?, ?, ?)",
    zip(
        [t.replace("T", " ") + ":00" for t in h["time"]],  # format czasu jak w GIOŚ
        h["temperature_2m"], h["wind_speed_10m"],
        h["precipitation"], h["relative_humidity_2m"],
    ),
)
db.commit()

for tabela in ("pomiary", "pogoda"):
    print(tabela, db.execute(f"SELECT COUNT(*), MIN(czas), MAX(czas) FROM {tabela}").fetchone())
