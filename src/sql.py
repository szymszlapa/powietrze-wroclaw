"""Uruchamia zapytanie z pliku: python src/sql.py sql/moje.sql"""
import sqlite3
import sys
from pathlib import Path

db = sqlite3.connect(Path(__file__).resolve().parent.parent / "data" / "powietrze.db")
kur = db.execute(Path(sys.argv[1]).read_text(encoding="utf-8"))
naglowki = [c[0] for c in kur.description]
wiersze = kur.fetchall()

# szerokosc kolumny = najdluzszy tekst, jaki sie w niej pojawia (razem z naglowkiem)
szer = [max(len(str(x)) for x in kolumna) for kolumna in zip(naglowki, *wiersze)]


def linia(wartosci):
    """Tekst do lewej, liczby do prawej."""
    return " | ".join(
        str(x).rjust(s) if isinstance(x, (int, float)) else str(x).ljust(s)
        for x, s in zip(wartosci, szer)
    )


print(linia(naglowki))
print("-+-".join("-" * s for s in szer))
for wiersz in wiersze:
    print(linia(wiersz))
