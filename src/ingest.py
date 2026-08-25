from google.cloud import storage

BUCKET_NAME = "quantumfinance-data-lake-gbs"
PREFIX = "mini-rag/documentos/"

cliente_cloud_storage = storage.Client()
bucket = cliente_cloud_storage.bucket(BUCKET_NAME)


def carregar_documentos(bucket, prefix):
    documentos = []

    blobs = bucket.list_blobs(prefix=prefix)

    for blob in blobs:
        if blob.name.endswith(".txt"):

            conteudo = blob.download_as_text(encoding="utf-8")

            documentos.append({
                "arquivo": blob.name,
                "conteudo": conteudo
            })

    return documentos


documentos = carregar_documentos(bucket, PREFIX)

print(documentos)