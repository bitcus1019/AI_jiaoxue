from __future__ import annotations

from typing import Dict, List

import chromadb

from src.core.config import AppConfig
from src.rag.embeddings import EmbeddingProvider


def retrieve_context(config: AppConfig, query: str, top_k: int | None = None) -> List[Dict[str, str]]:
    chroma_dir = config.resolve_path(config.paths.get("chroma_dir", "data/chroma"))
    client = chromadb.PersistentClient(path=str(chroma_dir))
    collection = client.get_or_create_collection(name="ai_jiaoxue_docs")

    k = top_k or int(config.rag.get("top_k", 4))
    embedder = EmbeddingProvider(config)
    q_emb = embedder.embed_query(query)

    result = collection.query(query_embeddings=[q_emb], n_results=k)
    docs = result.get("documents", [[]])[0]
    metas = result.get("metadatas", [[]])[0]
    out: List[Dict[str, str]] = []
    for doc, meta in zip(docs, metas):
        out.append({"text": doc, "source": (meta or {}).get("source", "unknown")})
    return out
