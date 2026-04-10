from __future__ import annotations

from typing import Any, Dict, List

import requests

from src.core.config import AppConfig


class VolcengineClientError(RuntimeError):
    pass


class VolcengineClient:
    def __init__(self, config: AppConfig) -> None:
        self._cfg = config
        volc = config.volcengine
        self.base_url = (volc.get("base_url") or "").rstrip("/")
        self.api_key = volc.get("api_key", "")
        self.chat_model = volc.get("model", "")
        self.embedding_model = volc.get("embedding_model", "")
        self.timeout = int(volc.get("timeout", 60))

    def _headers(self) -> Dict[str, str]:
        if not self.api_key or self.api_key == "YOUR_API_KEY":
            raise VolcengineClientError("volcengine.api_key 未配置，请在 config.yaml 中填写。")
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def chat(self, prompt: str, temperature: float = 0.2, max_tokens: int = 800) -> str:
        if not self.base_url:
            raise VolcengineClientError("volcengine.base_url 未配置。")
        if not self.chat_model or self.chat_model == "YOUR_CHAT_MODEL":
            raise VolcengineClientError("volcengine.model 未配置。")

        url = f"{self.base_url}/chat/completions"
        payload = {
            "model": self.chat_model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        resp = requests.post(url, headers=self._headers(), json=payload, timeout=self.timeout)
        if resp.status_code >= 300:
            raise VolcengineClientError(f"chat 调用失败: {resp.status_code} {resp.text}")
        data = resp.json()
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise VolcengineClientError(f"chat 响应格式异常: {data}") from exc

    def embeddings(self, texts: List[str]) -> List[List[float]]:
        if not self.base_url:
            raise VolcengineClientError("volcengine.base_url 未配置。")
        if not self.embedding_model or self.embedding_model == "YOUR_EMBEDDING_MODEL":
            raise VolcengineClientError(
                "embedding.provider=volcengine 时，volcengine.embedding_model 必须配置。"
            )
        url = f"{self.base_url}/embeddings"
        payload: Dict[str, Any] = {"model": self.embedding_model, "input": texts}
        resp = requests.post(url, headers=self._headers(), json=payload, timeout=self.timeout)
        if resp.status_code >= 300:
            raise VolcengineClientError(f"embeddings 调用失败: {resp.status_code} {resp.text}")
        data = resp.json()
        try:
            return [row["embedding"] for row in data["data"]]
        except (KeyError, TypeError) as exc:
            raise VolcengineClientError(f"embeddings 响应格式异常: {data}") from exc
