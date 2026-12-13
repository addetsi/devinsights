"""Local vector store (ChromaDB) for the Ask DataInsights RAG layer.

Stores and retrieves embedded compliance text. Embedding of text into
vectors lives in embeddings.py — this module only persists and searches.
"""

from pathlib import Path
from typing import Any, cast

import chromadb
from chromadb.api.types import QueryResult

CHROMA_PATH = "embeddings/chroma_db"
REPORTS = "compliance_reports"
SNAPSHOTS = "compliance_snapshots"


class VectorStore:
    def __init__(self, path: str = CHROMA_PATH) -> None:
        Path(path).mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=path)
        self.reports = self.client.get_or_create_collection(REPORTS)
        self.snapshots = self.client.get_or_create_collection(SNAPSHOTS)

    def _collection(self, name: str) -> chromadb.Collection:
        if name == REPORTS:
            return self.reports
        if name == SNAPSHOTS:
            return self.snapshots
        raise ValueError(f"Unknown collection: {name}")

    def add(
        self,
        collection: str,
        ids: list[str],
        documents: list[str],
        embeddings: list[list[float]],
        metadatas: list[dict[str, Any]],
    ) -> None:
        self._collection(collection).add(
            ids=ids,
            documents=documents,
            embeddings=cast("Any", embeddings),
            metadatas=cast("Any", metadatas),
        )

    def query(
        self,
        collection: str,
        query_embedding: list[float],
        n_results: int = 5,
    ) -> QueryResult:
        return self._collection(collection).query(
            query_embeddings=cast("Any", [query_embedding]),
            n_results=n_results,
        )
