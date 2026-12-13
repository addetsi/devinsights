"""Ingest compliance reports into the vector store (the write side of RAG).

We embed only report narrative / summary text — never raw event rows — so
the store holds analytic prose, not source data. Ids are deterministic
({report_date}-{n}), so re-ingesting a date upserts instead of duplicating.
"""

from streamlit_app.utils.embeddings import chunk_report, embed
from streamlit_app.utils.vector_store import REPORTS, VectorStore


def ingest_report(
    text: str,
    report_date: str,
    store: VectorStore | None = None,
) -> int:
    """Chunk, embed, and store one report. Returns the number of chunks stored."""
    vs = store or VectorStore()
    chunks = chunk_report(text)
    if not chunks:
        return 0
    vs.add(
        collection=REPORTS,
        ids=[f"{report_date}-{i}" for i in range(len(chunks))],
        documents=chunks,
        embeddings=embed(chunks),
        metadatas=[{"report_date": report_date} for _ in chunks],
    )
    return len(chunks)
