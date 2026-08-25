from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def criar_documents(documentos):
    docs_langchain = []

    for doc in documentos:
        docs_langchain.append(
            Document(
                page_content=doc["conteudo"],
                metadata={"arquivo": doc["arquivo"]}
            )
        )

    return docs_langchain


def criar_chunks(docs_langchain):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=150,
        chunk_overlap=30
    )

    chunks = splitter.split_documents(docs_langchain)

    return chunks