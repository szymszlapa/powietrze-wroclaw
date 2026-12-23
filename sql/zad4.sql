-- Zad. 4 (CTE)
-- Dla kazdego miesiaca: srednie PM2.5 w godzinach z temperatura ponizej i od 5 C.

WITH przedzialy_pm25 AS(
    SELECT strftime('%Y-%m', pom.czas) AS miesiac,
        CASE
            WHEN pog.temperatura < 5 THEN '1: <5'
            WHEN pog.temperatura >= 5 THEN '2: >=5'
            ELSE 'Blad w danych'
        END AS przedzial_temperatury,
        pom.wartosc
    FROM pogoda pog
    JOIN pomiary pom ON pog.czas = pom.czas
    WHERE wskaznik = 'PM2.5'
)
SELECT miesiac, 
    przedzial_temperatury, 
    ROUND(AVG(wartosc),1) as srednia
FROM przedzialy_pm25
GROUP BY miesiac, przedzial_temperatury
ORDER BY miesiac;