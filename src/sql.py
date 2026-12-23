"""Uruchamia zapytanie z pliku: python src/sql.py sql/moje.sql"""
import sqlite3
import sys
from pathlib import Path

db = sqlite3.connect(Path(__file__).resolve().parent.parent / "data" / "powietrze.db")
kur = db.execute(Path(sys.argv[1]).read_text(encoding="utf-8"))
print(" | ".join(c[0] for c in kur.description))
for wiersz in kur.fetchall():
    print(" | ".join(str(x) for x in wiersz))
