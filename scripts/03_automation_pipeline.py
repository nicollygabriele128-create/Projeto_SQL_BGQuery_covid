# ===============================
# IMPORTAÇÃO DE BIBLIOTECAS
# ===============================

import os
import sys
import logging
from datetime import datetime

import pandas as pd
from google.cloud import bigquery


# ===============================
# CONFIGURAÇÕES GERAIS
# ===============================

# ID do projeto no BigQuery
PROJECT_ID = "ebac-491113"

# Tabela que será consultada
TABLE = "ebac-491113.Caso_CovidDB.covid_19_geographic_distribution_worldwide"

# Localização do dataset (opcional)
DATASET_LOCATION = None


# ===============================
# CAMINHOS DE SAÍDA
# ===============================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "..", "data")

# Cria a pasta 'data' automaticamente se ela não existir
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

CSV_AGG = os.path.join(OUTPUT_DIR, "covid_agg_top20.csv")
PARQUET_TS = os.path.join(OUTPUT_DIR, "timeseries_brazil.parquet")
LOCAL_CSV_FALLBACK = os.path.join(BASE_DIR, "db_covid19.csv")


# ===============================
# CONFIGURAÇÃO DE LOGS
# ===============================

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

logger = logging.getLogger("aula3_automacao")


# ===============================
# FUNÇÃO: CRIAR CLIENTE BIGQUERY
# ===============================

def create_bq_client(project_id: str):

    try:
        client = bigquery.Client(project=project_id)

        logger.info(
            "BigQuery client criado - project=%s cred_type=%s",
            client.project,
            type(client._credentials),
        )

        return client

    except Exception as e:
        logger.exception("Erro ao criar BigQuery client: %s", e)
        raise


# ===============================
# FUNÇÃO: EXECUTAR QUERY
# ===============================

def run_query_to_df(client: bigquery.Client, sql: str, location: str = None) -> pd.DataFrame:

    logger.debug("Executando SQL: %s", sql.replace("\n", " ")[:500])

    if location:
        job = client.query(sql, location=location)
    else:
        job = client.query(sql)

    df = job.result().to_dataframe()

    return df


# ===============================
# FUNÇÃO: GARANTIR COLUNAS NUMÉRICAS
# ===============================

def ensure_int_columns(df: pd.DataFrame, cols):

    for col in cols:
        if col in df.columns:
            df[col] = (
                pd.to_numeric(df[col], errors="coerce")
                .fillna(0)
                .astype("int64")
            )

    return df


# ===============================
# FUNÇÃO PRINCIPAL
# ===============================

def main():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    start = datetime.utcnow()
    logger.info("Job iniciado: %s", start.isoformat())

    client = None
    df_preview = None
    df_agg = None
    df_ts = None

    try:

        # ===============================
        # CONEXÃO COM BIGQUERY
        # ===============================

        client = create_bq_client(PROJECT_ID)

        # ===============================
        # QUERY 1 - PREVIEW DOS DADOS
        # ===============================

        sql_preview = f"""
        SELECT *
        FROM `{TABLE}`
        LIMIT 10
        """

        df_preview = run_query_to_df(client, sql_preview, DATASET_LOCATION)

        logger.info("Query 1 executada - preview rows=%d", len(df_preview))

        print(df_preview.head())


        # ===============================
        # QUERY 2 - AGREGAÇÃO POR PAÍS
        # ===============================

        sql_agg = f"""
        SELECT
            countries_and_territories AS country_region,
            SUM(CAST(daily_confirmed_cases AS INT64)) AS total_confirmed,
            SUM(CAST(daily_deaths AS INT64)) AS total_deaths,
            SUM(CAST(confirmed_cases AS INT64)) AS total_confirmed_accumulated
        FROM `{TABLE}`
        GROUP BY country_region
        ORDER BY total_confirmed DESC
        LIMIT 20
        """

        df_agg = run_query_to_df(client, sql_agg, DATASET_LOCATION)

        logger.info("Query 2 executada - agg rows=%d", len(df_agg))

        df_agg = ensure_int_columns(
            df_agg,
            ["total_confirmed", "total_deaths", "total_confirmed_accumulated"],
        )

        print(df_agg.head())


        # ===============================
        # QUERY 3 - SÉRIE TEMPORAL BRASIL
        # ===============================

        sql_timeseries = f"""
        SELECT
            date,
            countries_and_territories AS country_region,
            SUM(CAST(daily_confirmed_cases AS INT64)) AS confirmed
        FROM `{TABLE}`
        WHERE countries_and_territories = 'Brazil'
        GROUP BY date, country_region
        ORDER BY date
        """

        df_ts = run_query_to_df(client, sql_timeseries, DATASET_LOCATION)

        logger.info("Query 3 executada - timeseries rows=%d", len(df_ts))

        df_ts["date"] = pd.to_datetime(df_ts["date"])

        print(df_ts.tail())


    except Exception as bq_err:

        logger.warning("Erro ao acessar BigQuery: %s", bq_err)

        if os.path.exists(LOCAL_CSV_FALLBACK):

            logger.info("Usando CSV local como alternativa")

            df_local = pd.read_csv(LOCAL_CSV_FALLBACK)

            df_local.to_csv(
                os.path.join(OUTPUT_DIR, "covid_local_copy.csv"),
                index=False,
            )

        else:

            logger.error("Nenhum CSV local disponível. Abortando.")
            raise


    # ===============================
    # SALVAMENTO DOS RESULTADOS
    # ===============================

    if df_agg is not None and not df_agg.empty:

        df_agg.to_csv(CSV_AGG, index=False)

        logger.info("Arquivo CSV de agregação salvo")


    if df_ts is not None and not df_ts.empty:

        try:

            df_ts.to_parquet(PARQUET_TS, index=False)

            logger.info("Arquivo Parquet salvo")

        except Exception:

            df_ts.to_csv(
                PARQUET_TS.replace(".parquet", ".csv"),
                index=False,
            )


    # ===============================
    # FINALIZAÇÃO
    # ===============================

    end = datetime.utcnow()

    duration = (end - start).total_seconds()

    logger.info("Job finalizado - duração: %.1f segundos", duration)


# ===============================
# PONTO DE ENTRADA
# ===============================

if __name__ == "__main__":
    main()

