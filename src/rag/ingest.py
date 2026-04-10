from __future__ import annotations

from typing import Dict, List

import chromadb
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

from src.core.config import AppConfig
from src.data.loaders.markdown_loader import load_markdown_documents
from src.rag.embeddings import EmbeddingProvider
from src.rag.splitter import split_document


def _build_collection(config: AppConfig):
    chroma_dir = config.resolve_path(config.paths.get("chroma_dir", "data/chroma"))
    chroma_dir.mkdir(parents=True, exist_ok=True)
    client = chromadb.PersistentClient(path=str(chroma_dir))
    # 这里传默认 embedding 函数仅用于兼容集合创建；
    # 实际 add/query 时我们显式传入 embeddings。
    embedding_fn = DefaultEmbeddingFunction()
    return client.get_or_create_collection(name="ai_jiaoxue_docs", embedding_function=embedding_fn)


def ingest_corpus(config: AppConfig) -> Dict[str, int]:
    corpus_dir = config.resolve_path(config.paths.get("corpus_dir", "Corpus"))
    docs = load_markdown_documents(corpus_dir)
    chunk_size = int(config.rag.get("chunk_size", 700))
    chunk_overlap = int(config.rag.get("chunk_overlap", 100))
    chunks: List[Dict[str, str]] = []
    for doc in docs:
        chunks.extend(split_document(doc, chunk_size=chunk_size, chunk_overlap=chunk_overlap))

    collection = _build_collection(config)
    existing = collection.get(include=[])
    existing_ids = existing.get("ids", [])
    if existing_ids:
        collection.delete(ids=existing_ids)
    if not chunks:
        return {"documents": 0, "chunks": 0}

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    texts = [c["text"] for c in chunks]
    metadatas = [{"source": c["source"]} for c in chunks]

    provider = EmbeddingProvider(config)
    embeddings = provider.embed_texts(texts)
    collection.add(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)
    return {"documents": len(docs), "chunks": len(chunks)}
