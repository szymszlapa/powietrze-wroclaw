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