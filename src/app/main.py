from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.core.config import load_config
from src.rag.ingest import ingest_corpus
from src.rag.pipeline import rag_chat

app = FastAPI(title="AI Jiaoxue RAG API")


class ChatRequest(BaseModel):
    question: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/ingest")
def ingest() -> dict:
    try:
        cfg = load_config()
        return ingest_corpus(cfg)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/chat")
def chat(req: ChatRequest) -> dict:
    try:
        cfg = load_config()
        return rag_chat(cfg, req.question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
