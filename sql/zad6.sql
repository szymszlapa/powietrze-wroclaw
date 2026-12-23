-- Zad. 6 (funkcje okna: ramka)
-- Kroczaca srednia PM10 z ostatnich 24 GODZIN dla kazdej stacji.
-- Uwaga: w danych moga byc luki. Czy "24 wiersze" to to samo co "24 godziny"?

WITH cte AS(
    SELECT
        stacja,
        czas,
        wartosc,
        AVG(wartosc) OVER (PARTITION BY stacja ORDER BY czas ROWS BETWEEN 23 PRECEDING AND CURRENT ROW) AS kroczaca
    FROM pomiary
    WHERE wskaznik = 'PM10' AND stacja LIKE '%Wiśniowa%'
)
SELECT *
FROM cte
ORDER BY stacja, czas