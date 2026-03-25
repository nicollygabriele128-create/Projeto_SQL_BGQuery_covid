# Bibliotecas
from google.cloud import bigquery
import pandas as pd
import os
import sys

# Config
PROJECT_ID = "ebac-491113"
TABLE = "ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide"
DATASET_LOCATION = None



# Cliente BIGQUERY
client = bigquery.Client(project=PROJECT_ID)


def run_query(query: str) -> bigquery.QueryJob:

    if DATASET_LOCATION:
        job_config = bigquery.QueryJobConfig()
        job_config.location = DATASET_LOCATION
        return client.query(query, job_config=job_config)
    else:
        return client.query(query)


# QUERY PREVIEW
sql_preview = f"""
SELECT *
FROM `{TABLE}`
LIMIT 5
"""

print(">>> QUERY PREVIEW 5 LINHAS")

try:
    df_preview = run_query(sql_preview).to_dataframe()
    print("Preview ROWS", len(df_preview))
    print(df_preview.head(10).to_string(index=False))

except Exception as e:
    print("Erro ai:", e)


#QUERY CONTAGEM DE CASOS POR PAÍS
# QUERY CONTAGEM DE CASOS POR PAÍS
sql_agg = f"""
SELECT 
countries_and_territories AS country_code,
SUM(CAST(daily_confirmed_cases AS INT64)) AS total_confirmed,
SUM(CAST(daily_deaths AS INT64)) AS total_deaths
FROM `{TABLE}`
GROUP BY countries_and_territories
ORDER BY total_confirmed DESC
LIMIT 5
"""

print(">>> TOP 5 PAÍSES COM MAIS CASOS")

try:
    df_agg = run_query(sql_agg).to_dataframe()
    print("Agg ROWS", len(df_agg))
    print(df_agg.head(5).to_string(index=False))

except Exception as e:
    print("Erro ai:", e)