-- Etap 1: SQL na danych o powietrzu i pogodzie (SQLite)
--
-- Tabele:
--   pomiary(stacja, wskaznik, czas, wartosc)           -- wartosc w ug/m3, co godzine
--   pogoda(czas, temperatura, wiatr, opad, wilgotnosc) -- C, km/h, mm, %
-- Czas to tekst 'RRRR-MM-DD GG:MM:SS'. Pogoda jest w UTC+1; pomiary GIOS wg opisu API tez,
-- ale 2026-03-29 nie ma godziny 02:00, a 03:00 jest dwa razy - do wyjasnienia.
-- PM10 z wyb. Conrada to pomiary DOBOWE (jeden wiersz na dzien, godzina 00:00).
--
-- Kazde rozwiazanie zapisz w osobnym pliku, np. sql/zad1.sql, i uruchom:
--   python src/sql.py sql/zad1.sql

-- Zad. 1 (GROUP BY)
-- Dla kazdej stacji i wskaznika: liczba wierszy, pierwszy i ostatni czas,
-- srednia i maksimum. Ile godzin brakuje, skoro rok ma 8760, a NULL-i nie ma?

-- Zad. 2 (daty, HAVING)
-- Srednie dobowe PM10. Ktore dni przekroczyly 50 ug/m3?
-- Licz tylko doby z co najmniej 18 pomiarami.

-- Zad. 3 (JOIN, CASE)
-- Srednie PM2.5 w przedzialach wiatru: <5, 5-10, 10-20, >=20 km/h.
-- Czy wiatr "przewiewa" smog?

-- Zad. 4 (CTE)
-- Dla kazdego miesiaca: srednie PM2.5 w godzinach z temperatura ponizej i od 5 C.

-- Zad. 5 (funkcje okna: ROW_NUMBER / RANK)
-- 3 najgorsze dni kazdego miesiaca wedlug sredniego PM2.5.

-- Zad. 6 (funkcje okna: ramka)
-- Kroczaca srednia PM10 z ostatnich 24 GODZIN dla kazdej stacji.
-- Uwaga: w danych moga byc luki. Czy "24 wiersze" to to samo co "24 godziny"?
