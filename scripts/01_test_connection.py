from google.cloud import bigquery
import os

client = bigquery.Client(project="ebac-491113")
print("client.project=",client.project)
print("Cred type=", type(client._credentials))

query = "SELECT CURRENT_DATE() AS DATA_DE_HOJE"

df =client.query(query).to_dataframe()
print(df)
