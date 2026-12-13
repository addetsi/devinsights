"""Local embeddings for the RAG layer.

One model embeds both stored report chunks and incoming questions, so
their vectors live in the same space and distances are comparable.
"""

from functools import lru_cache
from typing import cast

from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


@lru_cache(maxsize=1)
def get_model() -> SentenceTransformer:
    return SentenceTransformer(MODEL_NAME)


def embed(texts: list[str]) -> list[list[float]]:
    vectors = get_model().encode(texts, normalize_embeddings=True)
    return cast("list[list[float]]", vectors.tolist())


def embed_query(text: str) -> list[float]:
    return embed([text])[0]


def chunk_report(text: str) -> list[str]:
    chunks: list[str] = []
    current: list[str] = []
    for line in text.splitlines():
        if line.startswith("## ") and current:
            chunks.append("\n".join(current).strip())
            current = []
        current.append(line)
    if current:
        chunks.append("\n".join(current).strip())
    return [c for c in chunks if c]
