# 3. Dedicated Python loader instead of Azure Data Factory

Date: 2026-12-13

## Status

Accepted

## Context

JSONL landed in Blob must be loaded into the Azure SQL raw table. Azure Data
Factory (ADF) is the managed Azure option for this kind of copy.

## Decision

Load with a Python step in the pipeline container (pyodbc with
fast_executemany), not ADF.

## Consequences

- Full control, testable locally, no extra managed service or cost.
- One more piece of code to maintain.
- ADF would add a separate orchestration surface and cost for what is a single
  straightforward load. Revisit if loads grow to many sources or need
  in-flight transforms.
