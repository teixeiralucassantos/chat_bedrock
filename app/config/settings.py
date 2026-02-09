import os
from dotenv import load_dotenv

load_dotenv()

AWS_REGION = os.getenv("AWS_REGION", "us-east-1")

# Exemplo de modelo do Bedrock
BEDROCK_MODEL_ID = os.getenv(
    "BEDROCK_MODEL_ID",
    "amazon.titan-text-express-v1"
)

MAX_TOKENS = 512
TEMPERATURE = 0.3
