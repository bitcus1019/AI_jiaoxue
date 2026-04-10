from __future__ import annotations

import hashlib
from typing import List

from src.core.config import AppConfig
from src.core.volcengine_client import VolcengineClient


class EmbeddingProvider:
    def __init__(self, config: AppConfig) -> None:
        self._config = config
        self._provider = (config.embedding.get("provider") or "local_hash").lower()
        self._volc = VolcengineClient(config)

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        if self._provider == "volcengine":
            return self._volc.embeddings(texts)
        return [self._hash_embedding(t) for t in texts]

    def embed_query(self, text: str) -> List[float]:
        return self.embed_texts([text])[0]

    @staticmethod
    def _hash_embedding(text: str, dim: int = 256) -> List[float]:
        vec = [0.0] * dim
        words = text.split()
        if not words:
            return vec
        for w in words:
            digest = hashlib.sha256(w.encode("utf-8")).digest()
            idx = int.from_bytes(digest[:4], "little") % dim
            sign = 1.0 if digest[4] % 2 == 0 else -1.0
            vec[idx] += sign
        norm = sum(v * v for v in vec) ** 0.5 or 1.0
        return [v / norm for v in vec]
