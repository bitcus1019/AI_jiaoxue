from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict

import yaml


@dataclass
class AppConfig:
    raw: Dict[str, Any]
    project_root: Path

    @property
    def volcengine(self) -> Dict[str, Any]:
        return self.raw.get("volcengine", {})

    @property
    def paths(self) -> Dict[str, Any]:
        return self.raw.get("paths", {})

    @property
    def rag(self) -> Dict[str, Any]:
        return self.raw.get("rag", {})

    @property
    def server(self) -> Dict[str, Any]:
        return self.raw.get("server", {})

    @property
    def embedding(self) -> Dict[str, Any]:
        return self.raw.get("embedding", {})

    def resolve_path(self, value: str) -> Path:
        path = Path(value)
        if path.is_absolute():
            return path
        return self.project_root / path


def load_config(config_path: str | Path = "config.yaml") -> AppConfig:
    cfg_path = Path(config_path).resolve()
    with cfg_path.open("r", encoding="utf-8") as f:
        raw = yaml.safe_load(f) or {}
    return AppConfig(raw=raw, project_root=cfg_path.parent)
