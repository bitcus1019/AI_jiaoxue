from __future__ import annotations

from typing import Dict, List

from src.core.config import AppConfig
from src.core.volcengine_client import VolcengineClient


def generate_answer(config: AppConfig, question: str, contexts: List[Dict[str, str]]) -> str:
    ctx_lines = []
    for i, c in enumerate(contexts, start=1):
        ctx_lines.append(f"[{i}] 来源: {c['source']}\n{c['text']}")
    context_block = "\n\n".join(ctx_lines) if ctx_lines else "无可用检索上下文。"

    prompt = (
        "你是教学助理。请严格基于给定语料回答，无法确定时明确说明。\n"
        f"问题：{question}\n\n"
        f"检索上下文：\n{context_block}\n\n"
        "请给出：1) 简明答案 2) 对应引用编号。"
    )
    client = VolcengineClient(config)
    return client.chat(prompt)
