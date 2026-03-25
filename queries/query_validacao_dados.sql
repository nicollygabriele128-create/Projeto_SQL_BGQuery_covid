-- 4. VALIDAÇÃO DE DADOS (Qualidade)
-- Objetivo: Verificar se existem registros com contagem de casos negativa ou nula.
SELECT 
    count(*) AS registros_com_erro
FROM `ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide`
WHERE confirmed_cases < 0 OR confirmed_cases IS NULL;