# Mini RAG com Vertex AI, Gemini e LangChain

Projeto de estudo que implementa uma arquitetura RAG (Retrieval-Augmented Generation) utilizando Python e serviços da Google Cloud.

## Objetivo

Construir um assistente capaz de responder perguntas com base em documentos armazenados no Google Cloud Storage.

A aplicação recupera os trechos semanticamente mais relevantes e os utiliza como contexto para o Gemini gerar uma resposta fundamentada.

## Arquitetura

Documentos
→ Google Cloud Storage
→ Python
→ LangChain
→ Chunking
→ Vertex AI Embeddings
→ Base vetorial
→ Vector Search
→ Top-K
→ Contexto
→ Gemini
→ Resposta

## Tecnologias

- Python
- Google Cloud Platform
- Cloud Storage
- Vertex AI
- Gemini
- LangChain
- Scikit-learn

## Fluxo

### 1. Ingestão

Os documentos são armazenados no Cloud Storage e carregados pela aplicação Python.

### 2. Chunking

Os documentos são convertidos para objetos `Document` do LangChain e divididos em chunks menores utilizando `RecursiveCharacterTextSplitter`.

Cada chunk mantém metadados sobre o documento de origem.

### 3. Embeddings

Os chunks são enviados para um modelo de embeddings no Vertex AI e transformados em representações vetoriais.

### 4. Retrieval

A pergunta do usuário também é transformada em embedding.

A aplicação utiliza similaridade de cosseno para comparar o vetor da pergunta com os vetores dos chunks e recuperar os resultados mais relevantes (Top-K).

> Neste projeto educacional, a busca vetorial é executada localmente em memória. Em uma arquitetura de maior escala, essa camada pode ser substituída por uma solução gerenciada de Vector Search/Vector Database.

### 5. Generation

Os chunks recuperados são combinados para formar o contexto enviado ao Gemini.

O prompt orienta o modelo a responder somente com base no contexto recuperado e informar quando não houver informação suficiente.

## Estrutura

mini-rag-vertex/
├── documentos/
├── src/
│   ├── ingest.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── generation.py
│   └── main.py
├── .gitignore
├── requirements.txt
└── README.md

## Exemplo

Pergunta:

"Quantos dias por semana os colaboradores podem trabalhar de home office?"

Fluxo:

Pergunta
→ Embedding
→ Vector Search
→ Top-K
→ Contexto recuperado
→ Gemini
→ Resposta

Também é possível testar perguntas cuja informação não existe nos documentos. Nesse caso, o modelo é instruído a informar que não encontrou contexto suficiente.

## Conceitos praticados

- RAG
- LLMs
- Prompt Engineering
- Chunking
- Chunk Overlap
- Embeddings
- Vector Search
- Similaridade de cosseno
- Top-K
- Metadados
- Grounding
- Google Cloud Storage
- Vertex AI
- Gemini
- LangChain

## Próximas evoluções

- Utilizar Vector Search gerenciado
- Adicionar threshold de relevância
- Adicionar reranking
- Suporte a PDFs
- Criar API para consumo da aplicação
- Adicionar observabilidade e avaliações
- Evoluir para arquitetura com agentes e tools