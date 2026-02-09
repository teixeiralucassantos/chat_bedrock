from app.services.bedrock_client import chamar_modelo
from app.config.settings import (
    BEDROCK_MODEL_ID,
    MAX_TOKENS,
    TEMPERATURE
)
from app.logger import log


def conversar(pergunta: str) -> str:

    log(f"Pergunta recebida: {pergunta}")

    prompt = f"""
    Você é um assistente útil e objetivo.

    Pergunta do usuário:
    {pergunta}

    Responda de forma clara e profissional.
    """

    resposta = chamar_modelo(
        prompt=prompt,
        model_id=BEDROCK_MODEL_ID,
        max_tokens=MAX_TOKENS,
        temperature=TEMPERATURE
    )

    log("Resposta gerada pelo modelo")

    return resposta
