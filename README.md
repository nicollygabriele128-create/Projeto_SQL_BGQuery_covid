# 📊 Global COVID-19 Analytics: Automação com SQL e Python

Este projeto apresenta uma solução completa de análise de dados sobre a pandemia de COVID-19, utilizando dados públicos hospedados no **Google BigQuery**. O foco principal foi a criação de um pipeline que une consultas SQL avançadas e scripts de automação em Python para extração e armazenamento eficiente.

---

## 🏗️ Estrutura do Projeto

O projeto foi organizado para seguir as melhores práticas de engenharia de dados, dividindo as responsabilidades em pastas específicas:
* **`scripts/`**: Automação em Python para extração de dados e fallback local.
* **`queries/`**: Consultas SQL estruturadas para análise de impacto e qualidade.
* **`data/`**: Repositório de arquivos gerados (CSV e Parquet).

---

## 🔍 Validação e Extração no BigQuery

Antes da automação, realizei a exploração e validação técnica diretamente no console do Google Cloud. Isso garantiu que as métricas de casos e mortes fossem consistentes antes de seguirem para o pipeline de dados.

![Validação de Dados no Console do BigQuery](./bigquery_validation.png)
*Legenda: Execução de query de qualidade processando 1.1 GB de dados, confirmando zero registros com erro.*

---

## 🛠️ Tecnologias e Técnicas Aplicadas

* **Google BigQuery (SQL):** Uso de funções como `SAFE_DIVIDE`, `SUM`, e cláusulas `HAVING` para análises de letalidade e impacto por país.
* **Python Automation:** Scripts utilizando `google-cloud-bigquery` e `pandas` para extração automática.
* **Otimização de Armazenamento:** Implementação de exportação em formato **Parquet**, reduzindo o espaço em disco e acelerando leituras futuras.
* **Data Quality:** Criação de queries específicas para detecção de valores nulos ou negativos.

---

## 📈 Resultados da Análise

As análises permitiram identificar:
1.  **Impacto Global:** Ranking das 10 nações com maior volume de casos acumulados.
2.  **Sazonalidade:** Evolução mensal das mortes em 2020, identificando os picos da primeira e segunda onda.
3.  **Métrica de Gravidade:** Cálculo da taxa de letalidade por território.

---
**Projeto desenvolvido por Nicolly Gabriele** *Aspiring Data Analyst | SQL | Python | Cloud Data*