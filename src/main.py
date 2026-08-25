from ingest     import carregar_documentos, bucket, PREFIX
from chunking   import criar_documents, criar_chunks
from embeddings import gerar_embedding
from embeddings import gerar_embeddings_chunks
from retrieval  import buscar_chunks
from generation import gerar_resposta

documentos = carregar_documentos(bucket, PREFIX)

docs_langchain = criar_documents(documentos)

chunks = criar_chunks(docs_langchain)


for i, chunk in enumerate(chunks):
    print(f"\n--- CHUNK {i + 1} ---")
    print(chunk.page_content)
    print("METADADOS:", chunk.metadata)


primeiro_chunk = chunks[1]

vetor = gerar_embedding(
    primeiro_chunk.page_content
)

# print("\nTEXTO:")
# print(primeiro_chunk.page_content)

# print("\nPRIMEIROS 10 NÚMEROS DO EMBEDDING:")
# print(vetor[:10])

# print("\nTAMANHO DO VETOR:")
# print(len(vetor))

base_vetorial = gerar_embeddings_chunks(chunks)

# print("\nTOTAL DE VETORES:")
# print(len(base_vetorial))


pergunta = input()

resultados = buscar_chunks(
    pergunta,
    base_vetorial,
    top_k=3
)

print("\nPERGUNTA:")
print(pergunta)

print("\nTOP 3 CHUNKS:")

for resultado in resultados:
    print("\n----------------")
    print("Similaridade:", resultado["similaridade"])
    print("Arquivo:", resultado["metadata"]["arquivo"])
    print("Texto:", resultado["texto"])


resposta = gerar_resposta(
    pergunta,
    resultados
)

print("\n==============================")
print("RESPOSTA FINAL:")
print(resposta)
print("==============================")