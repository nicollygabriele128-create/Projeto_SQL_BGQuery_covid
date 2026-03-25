-- 2. ANÁLISE TEMPORAL (Pico de 2020)
-- Objetivo: Observar a evolução mensal das mortes no primeiro ano.
SELECT 
    month,
    SUM(deaths) AS total_mortes_mes
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
WHERE year = 2020
GROUP BY month
ORDER BY month ASC;