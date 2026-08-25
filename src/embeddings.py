import vertexai
from vertexai.language_models import TextEmbeddingModel, TextEmbeddingInput

PROJECT_ID = "quantumfinance-data-platform"
LOCATION = "southamerica-east1"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION
)

modelo_embedding = TextEmbeddingModel.from_pretrained(
    "gemini-embedding-001"
)


def gerar_embedding(texto, task_type="RETRIEVAL_DOCUMENT"):
    entrada = TextEmbeddingInput(
        texto,
        task_type=task_type
    )

    resultado = modelo_embedding.get_embeddings([entrada])

    return resultado[0].values

def gerar_embeddings_chunks(chunks):
    base_vetorial = []

    for chunk in chunks:
        vetor = gerar_embedding(chunk.page_content)

        base_vetorial.append({
            "texto": chunk.page_content,
            "metadata": chunk.metadata,
            "vetor": vetor
        })

    return base_vetorial