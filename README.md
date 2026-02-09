# Chat com LLM via Amazon Bedrock

Interface simples em Python para conversar com modelos LLM hospedados no Amazon Bedrock.

## Tecnologias

- Python
- AWS Bedrock
- Boto3
- APIs LLM

## Configuração

Criar arquivo .env na raiz:

AWS_REGION=us-east-1
BEDROCK_MODEL_ID=amazon.titan-text-express-v1

É necessário ter credenciais AWS configuradas:

aws configure

## Instalação

pip install -r requirements.txt

## Executar

python -m app.main

## Funcionamento

- Entrada via terminal  
- Envio para Bedrock  
- Resposta do modelo  
- Logs da conversa
