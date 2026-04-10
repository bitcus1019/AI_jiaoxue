from __future__ import annotations

from typing import Dict, List

from src.core.config import AppConfig
from src.rag.generator import generate_answer
from src.rag.retrieve import retrieve_context


def rag_chat(config: AppConfig, question: str) -> Dict[str, List[Dict[str, str]] | str]:
    contexts = retrieve_context(config, query=question)
    answer = generate_answer(config, question=question, contexts=contexts)
    return {"answer": answer, "contexts": contexts}
