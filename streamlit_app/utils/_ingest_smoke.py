from streamlit_app.utils.ingest import ingest_report
from streamlit_app.utils.rag_chain import answer_question

wk40 = """# Compliance Report

## Summary
Pass rate 82% across 40 repositories.

## Flagged Repositories
3 repos flagged: api-gateway, auth-svc, billing.
"""
wk41 = """# Compliance Report

## Summary
Pass rate rose to 91% across 41 repositories.

## Flagged Repositories
1 repo flagged: billing.
"""

print("wk40 chunks:", ingest_report(wk40, "2026-week-40"))
print("wk41 chunks:", ingest_report(wk41, "2026-week-41"))

out = answer_question("has billing been flagged more than once?")
print("\nANSWER:\n", out["answer"])
print("\nSOURCES:", out["sources"])
