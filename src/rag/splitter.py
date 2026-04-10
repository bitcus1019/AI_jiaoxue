from __future__ import annotations

from typing import Dict, List


def split_document(
    doc: Dict[str, str], chunk_size: int = 700, chunk_overlap: int = 100
) -> List[Dict[str, str]]:
    source = doc["source"]
    text = doc["text"]
    lines = text.splitlines()
    sections: List[str] = []
    buf: List[str] = []
    for line in lines:
        if line.strip().startswith("#") and buf:
            sections.append("\n".join(buf))
            buf = [line]
        else:
            buf.append(line)
    if buf:
        sections.append("\n".join(buf))

    chunks: List[Dict[str, str]] = []
    for sec in sections:
        start = 0
        while start < len(sec):
            end = min(start + chunk_size, len(sec))
            chunk = sec[start:end].strip()
            if chunk:
                chunks.append({"source": source, "text": chunk})
            if end >= len(sec):
                break
            start = max(end - chunk_overlap, 0)
    return chunks
