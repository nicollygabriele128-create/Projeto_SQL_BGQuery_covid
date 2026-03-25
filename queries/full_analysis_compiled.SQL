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

-- 2. ANÁLISE TEMPORAL (Pico de 2020)
-- Objetivo: Observar a evolução mensal das mortes no primeiro ano.
SELECT 
    month,
    SUM(deaths) AS total_mortes_mes
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
WHERE year = 2020
GROUP BY month
ORDER BY month ASC;

-- 3. CÁLCULO DE LETALIDADE
-- Objetivo: Calcular a porcentagem de mortes em relação aos casos confirmados.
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

-- 4. VALIDAÇÃO DE DADOS (Qualidade)
-- Objetivo: Verificar se existem registros com contagem de casos negativa ou nula.
SELECT 
    count(*) AS registros_com_erro
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
WHERE confirmed_cases < 0 OR confirmed_cases IS NULL;