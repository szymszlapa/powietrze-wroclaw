-- Zad. 1 (GROUP BY)
-- Dla kazdej stacji i wskaznika: liczba wierszy, pierwszy i ostatni czas,
-- srednia i maksimum. Ile godzin brakuje, skoro rok ma 8760, a NULL-i nie ma?

SELECT  stacja,
        wskaznik,
        COUNT(*),
        MIN(czas),
        MAX(czas),
        ROUND(AVG(wartosc),1) AS srednia,
        MAX(wartosc)
FROM pomiary
GROUP BY stacja,
        wskaznik;