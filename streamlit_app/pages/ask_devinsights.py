"""Ask DataInsights — natural-language Q&A over compliance history (RAG)."""

from typing import Any

import streamlit as st

from streamlit_app.utils.rag_chain import answer_question


def _current_data() -> str:
    """Pull live gold-layer facts; empty string when SQL is unreachable."""
    try:
        from streamlit_app.utils.report_data import build_report_summary

        summary: dict[str, Any] = build_report_summary()
        return "\n".join(f"{k}: {v}" for k, v in summary.items())
    except Exception as exc:
        st.caption(f"Current data unavailable (offline): {exc}")
        return ""


st.title("Ask DataInsights")
st.caption("Ask about compliance history. Answers are grounded in past reports.")

question = st.text_input(
    "Your question",
    placeholder="e.g. which repositories were flagged recently?",
)

if st.button("Ask") and question:
    with st.spinner("Retrieving and reasoning..."):
        result = answer_question(question, current_data=_current_data())
    st.markdown(result["answer"])
    with st.expander("Sources"):
        for src in result["sources"]:
            st.write(src)
