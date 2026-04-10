from __future__ import annotations

from pathlib import Path
from typing import Callable, Dict, List

from src.data.loaders.markdown_loader import load_markdown_documents

Loader = Callable[[Path], List[dict]]


def get_loader_registry() -> Dict[str, Loader]:
    # 预留扩展：后续可在此注册 .docx/.pdf 等加载器
    return {
        ".md": load_markdown_documents,
    }
