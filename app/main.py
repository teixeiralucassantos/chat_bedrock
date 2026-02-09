from app.services.chat import conversar
from app.logger import log


def iniciar_chat():

    log("==== CHAT BEDROCK INICIADO ====")

    print("Digite 'sair' para encerrar\n")

    while True:

        pergunta = input("Você: ")

        if pergunta.lower() == "sair":
            break

        try:
            resposta = conversar(pergunta)

            print("\nAssistente:")
            print(resposta)
            print("\n")

        except Exception as e:
            log(f"Erro: {str(e)}")
            print("Erro ao chamar o modelo")


if __name__ == "__main__":
    iniciar_chat()
