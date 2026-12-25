-- Zad. 2 (daty, HAVING)
-- Srednie dobowe PM10. Ktore dni przekroczyly 50 ug/m3?
-- Licz tylko doby z co najmniej 18 pomiarami.

SELECT stacja,
    DATE(czas) AS dzien,
    COUNT(*) as liczba_pomiarow,
    ROUND(AVG(wartosc),1) as srednia
FROM pomiary
WHERE stacja LIKE '%Wiśniowa%'
    AND wskaznik = 'PM10'
GROUP BY stacja, dzien
HAVING AVG(wartosc) > 50 AND COUNT(*) >= 18
UNION ALL
SELECT stacja,
    DATE(czas) AS dzien,
    COUNT(*) as liczba_pomiarow,
    ROUND(AVG(wartosc),1) as srednia
FROM pomiary
WHERE stacja LIKE '%Conrada%'
    AND wskaznik = 'PM10'
GROUP BY stacja, dzien
HAVING AVG(wartosc) > 50
ORDER BY srednia DESC;
-- alternatywnie
/* SELECT stacja,
    DATE(czas) AS dzien,
    COUNT(*) AS liczba_pomiarow,
    ROUND(AVG(wartosc), 1) AS srednia
FROM pomiary
WHERE wskaznik = 'PM10'
GROUP BY stacja, dzien
HAVING AVG(wartosc) > 50
   AND (stacja LIKE '%Conrada%' OR COUNT(*) >= 18)
ORDER BY srednia DESC; */