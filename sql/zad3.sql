-- Zad. 3 (JOIN, CASE)
-- Srednie PM2.5 w przedzialach wiatru: <5, 5-10, 10-20, >=20 km/h.
-- Czy wiatr "przewiewa" smog?

SELECT 
    CASE 
        WHEN pog.wiatr < 5 THEN '1: <5'
        WHEN pog.wiatr < 10 THEN '2: 5-10'
        WHEN pog.wiatr < 20 THEN '3: 10-20'
        WHEN pog.wiatr >= 20 THEN '4: >=20'
        ELSE 'Blad w danych'
    END AS predkosc_wiatru,
    COUNT(*) AS liczba_pomiarow,
    ROUND(AVG(pom.wartosc),1) as srednia
FROM pogoda pog
JOIN pomiary pom on pom.czas = pog.czas
WHERE pom.wskaznik = 'PM2.5'
GROUP BY 
    CASE 
        WHEN pog.wiatr < 5 THEN '1: <5'
        WHEN pog.wiatr < 10 THEN '2: 5-10'
        WHEN pog.wiatr < 20 THEN '3: 10-20'
        WHEN pog.wiatr >= 20 THEN '4: >=20'
        ELSE 'Blad w danych'
    END
ORDER BY predkosc_wiatru;
