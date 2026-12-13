"""RAG orchestration for Ask DataInsights.

Pipeline: question -> embed -> retrieve similar report chunks ->
combine with current gold facts -> Claude (grounded) -> answer + sources.
"""

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, cast

from streamlit_app.utils.claude_client import ask_claude
from streamlit_app.utils.embeddings import embed_query
from streamlit_app.utils.vector_store import REPORTS, VectorStore

RAG_SYSTEM = (
    "You are a compliance analyst assistant for the DevInsights platform. "
    "Answer ONLY from the retrieved report excerpts and current data provided "
    "below. If the context does not contain the answer, say you do not have "
    "that data rather than guessing. Do not invent numbers, repositories, or "
    "trends. Cite the source label (e.g. [week 41]) next to any figure you use."
)


def _format_context(documents: list[str], metadatas: list[dict[str, Any]]) -> str:
    blocks: list[str] = []
    for doc, meta in zip(documents, metadatas, strict=True):
        label = meta.get("report_date") or meta.get("week") or meta.get("id") or "unknown"
        blocks.append(f"[source: {label}]\n{doc}")
    return "\n\n".join(blocks)


def _sources(ids: list[str], metadatas: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"id": cid, **meta} for cid, meta in zip(ids, metadatas, strict=True)]


LOG_PATH = "logs/rag_queries.jsonl"


def _log_query(question: str, sources: list[dict[str, Any]]) -> None:
    Path(LOG_PATH).parent.mkdir(parents=True, exist_ok=True)
    record: dict[str, Any] = {
        "timestamp": datetime.now(UTC).isoformat(),
        "question": question,
        "retrieved": [s.get("id") for s in sources],
    }
    with open(LOG_PATH, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(record) + "\n")


def answer_question(
    question: str,
    current_data: str = "",
    n_results: int = 4,
    store: VectorStore | None = None,
) -> dict[str, Any]:
    vs = store or VectorStore()
    qvec = embed_query(question)
    res = vs.query(REPORTS, query_embedding=qvec, n_results=n_results)

    documents = (res["documents"] or [[]])[0]
    metadatas = cast("list[dict[str, Any]]", (res["metadatas"] or [[]])[0])
    ids = (res["ids"] or [[]])[0]

    context = _format_context(documents, metadatas)
    sources = _sources(ids, metadatas)
    _log_query(question, sources)
    user = (
        f"Question: {question}\n\n"
        f"Retrieved report excerpts:\n{context or '(none)'}\n\n"
        f"Current data:\n{current_data or '(none provided)'}"
    )
    answer = ask_claude(RAG_SYSTEM, user)
    return {"answer": answer, "sources": sources}
