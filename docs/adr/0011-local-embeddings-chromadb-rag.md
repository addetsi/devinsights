# 11. Local embeddings and ChromaDB for the RAG layer

Date: 2026-12-13

## Status

Accepted

## Context

The Ask DataInsights feature needs vector search over compliance report
history to answer natural-language questions.

## Decision

Embed with sentence-transformers (all-MiniLM-L6-v2) locally and store vectors
in a persistent ChromaDB. Only the final grounded prompt is sent to Claude.

## Consequences

- Report text is never sent anywhere to be embedded; embedding is local and
  effectively free.
- One embedding model fixes the collection dimension (384); switching models
  means re-creating the collection, not appending.
- For a multi-user, hosted deployment the production path is a managed vector
  store (e.g. Azure AI Search). Fine as local-first for now.
