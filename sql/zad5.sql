-- Zad. 5 (funkcje okna: ROW_NUMBER / RANK)
-- 3 najgorsze dni kazdego miesiaca wedlug sredniego PM2.5.

WITH srednia_dnia AS(
    SELECT stacja,
        DATE(czas) as dzien,
        ROUND(AVG(wartosc),1) as srednia
    FROM pomiary
    WHERE wskaznik = 'PM2.5'
    GROUP BY stacja, DATE(czas)
),
z_numerem AS(
    SELECT
        stacja,
        dzien,
        srednia,
        ROW_NUMBER() OVER (PARTITION BY stacja, strftime('%Y-%m', dzien) ORDER BY srednia DESC) AS ranking
    FROM srednia_dnia
)
SELECT *
FROM z_numerem
WHERE ranking <= 3
ORDER BY stacja, strftime('%Y-%m', dzien), ranking;