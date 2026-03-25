-- 1. ANÁLISE DE IMPACTO POR PAÍS
-- Objetivo: Total de casos e mortes para identificar as regiões mais afetadas.
SELECT 
    countries_and_territories,
    SUM(confirmed_cases) AS total_casos,
    SUM(deaths) AS total_mortes
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
GROUP BY 1
ORDER BY total_casos DESC
LIMIT 10;