import json
from openai import AzureOpenAI
import config
from prompts.classification import SYSTEM_PROMPT

# Inicializamos el cliente de Azure usando tu config.py
client = AzureOpenAI(
    azure_endpoint=config.AZURE_OPENAI_ENDPOINT,
    api_key=config.AZURE_OPENAI_API_KEY,
    api_version="2024-02-15-preview"  # Versión estándar recomendada
)

def clasificar_ticket_ia(texto_usuario: str):
    response = client.chat.completions.create(
        model=config.AZURE_OPENAI_DEPLOYMENT_NAME,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": texto_usuario}
        ],
        response_format={ "type": "json_object" }, # ¡Magia pura! Obliga a devolver JSON
        temperature=0.3 # Temperatura baja para que sea analítico y no creativo
    )
    
    # Extraemos el texto JSON y lo convertimos a un diccionario de Python
    resultado_str = response.choices[0].message.content
    return json.loads(resultado_str)