from google import genai
from google.genai.types import HttpOptions

PROJECT_ID = "quantumfinance-data-platform"
LOCATION = "southamerica-east1"

client = genai.Client(
    vertexai=True,
    project=PROJECT_ID,
    location=LOCATION,
    http_options=HttpOptions(api_version="v1")
)


def gerar_resposta(pergunta, resultados):

    contexto = "\n\n".join(
        resultado["texto"]
        for resultado in resultados
    )

    prompt = f"""
Você é um assistente interno da empresa.

Use SOMENTE as informações presentes no CONTEXTO.

Se a resposta não estiver no contexto, informe que não encontrou
informação suficiente.

CONTEXTO:
{contexto}

PERGUNTA:
{pergunta}

Responda de forma objetiva.
"""

    resposta = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return resposta.text