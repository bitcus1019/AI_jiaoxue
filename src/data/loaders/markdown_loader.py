from __future__ import annotations

from pathlib import Path
from typing import Dict, List


def load_markdown_documents(corpus_dir: Path) -> List[Dict[str, str]]:
    docs: List[Dict[str, str]] = []
    for file_path in sorted(corpus_dir.rglob("*.md")):
        text = file_path.read_text(encoding="utf-8", errors="ignore").strip()
        if not text:
            continue
        docs.append({"source": str(file_path), "text": text})
    return docs
