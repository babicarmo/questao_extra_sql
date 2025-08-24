import basedosdados as bd
import pandas as pd

query = """
SELECT *
FROM `basedosdados.br_me_rais.microdados_estabelecimentos`
WHERE id_municipio IN ('3304557', '3550308')  -- RJ e SP
  AND ano BETWEEN 2019 AND 2023
  AND quantidade_vinculos_ativos > 0
"""

df = bd.read_sql(query, billing_project_id="western-verve-470007-h8")

df.to_csv("resultado.csv", index=False)
print("Arquivo 'resultado.csv' criado com sucesso!")



