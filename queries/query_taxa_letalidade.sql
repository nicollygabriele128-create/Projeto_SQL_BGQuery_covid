SELECT 
    countries_and_territories,
    SUM(confirmed_cases) AS total_casos,
    SUM(deaths) AS total_mortes,
    ROUND(SAFE_DIVIDE(SUM(deaths), SUM(confirmed_cases)) * 100, 2) AS taxa_letalidade_porcentagem
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
GROUP BY 1
HAVING total_casos > 1000
ORDER BY taxa_letalidade_porcentagem DESC
LIMIT 10;