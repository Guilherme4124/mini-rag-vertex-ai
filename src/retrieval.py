from sklearn.metrics.pairwise import cosine_similarity
from embeddings import gerar_embedding


def buscar_chunks(pergunta, base_vetorial, top_k=3):

    
    vetor_pergunta = gerar_embedding(
        pergunta,
        task_type="RETRIEVAL_QUERY"
    )

    resultados = []

   
    for item in base_vetorial:

        similaridade = cosine_similarity(
            [vetor_pergunta],
            [item["vetor"]]
        )[0][0]

        resultados.append({
            "texto": item["texto"],
            "metadata": item["metadata"],
            "similaridade": similaridade
        })

    # maior similaridade primeiro
    resultados.sort(
        key=lambda x: x["similaridade"],
        reverse=True
    )

    # retorna somente os Top-K
    return resultados[:top_k]