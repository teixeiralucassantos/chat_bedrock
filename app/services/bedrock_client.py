import boto3
import json
from app.config.settings import AWS_REGION
from app.logger import log

def get_bedrock_client():
    log("Criando cliente do Amazon Bedrock")

    client = boto3.client(
        service_name="bedrock-runtime",
        region_name=AWS_REGION
    )

    return client


def chamar_modelo(prompt: str, model_id: str,
                  max_tokens: int,
                  temperature: float):

    client = get_bedrock_client()

    body = {
        "inputText": prompt,
        "textGenerationConfig": {
            "maxTokenCount": max_tokens,
            "temperature": temperature
        }
    }

    log(f"Chamando modelo {model_id}")

    response = client.invoke_model(
        modelId=model_id,
        body=json.dumps(body)
    )

    resposta = json.loads(response["body"].read())

    texto = resposta.get("results")[0].get("outputText")

    return texto
