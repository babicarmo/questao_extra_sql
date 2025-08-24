# Questão EXTRA – SQL/Python

Este script conecta à Base dos Dados (RAIS) usando a biblioteca `basedosdados` e extrai informações da tabela `microdados_estabelecimentos`.

O objetivo é identificar os **estabelecimentos com trabalhadores com vínculo ativo** nas cidades do **Rio de Janeiro (RJ) e São Paulo (SP)**, para os anos de **2019 a 2023**.

## FUNCIONAMENTO

1. **Consulta SQL**: filtra os registros pelas cidades e pelos anos desejados, garantindo que apenas estabelecimentos com vínculos ativos sejam retornados.  
2. **Conexão com o Google Cloud**: utiliza a biblioteca `basedosdados` e o projeto configurado no Google Cloud para executar a query.  
3. **Geração do CSV**: o script salva os dados em um arquivo `resultado.csv`. **O CSV não está incluído no repositório** devido ao limite de tamanho do GitHub, mas pode ser gerado localmente executando o script.

## COMO USAR

1. Instale a biblioteca `basedosdados`:

```bash
pip install basedosdados

2. Configure o ID do seu projeto do Google Cloud no script (billing_project_id).
3. Execute o script:

## python script_extra_sql.py ## 

E aí o arquivo resultado.csv será criado na mesma pasta do script.

# OBSERVAÇÕES 

O CSV não foi incluído para evitar problemas com o limite de 100 MB do GitHub.

Qualquer pessoa com acesso ao projeto do Google Cloud pode gerar os dados localmente usando este script.
