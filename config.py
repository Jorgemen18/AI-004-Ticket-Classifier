import os
from dotenv import load_dotenv

# Cargamos las variables ocultas del .env
load_dotenv()

# Las exportamos como constantes limpias para que el resto del programa las use
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
AZURE_OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
AZURE_OPENAI_DEPLOYMENT_NAME = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")