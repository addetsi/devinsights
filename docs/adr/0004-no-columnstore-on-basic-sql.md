# 4. No columnstore indexes on Azure SQL Basic tier

Date: 2026-12-13

## Status

Accepted

## Context

dbt gold models materialize for analytics, where columnstore indexes are the
usual default. Azure SQL Basic tier does not support columnstore.

## Decision

Set `+as_columnstore: false` on gold models.

## Consequences

- Gold tables are rowstore; adequate at current (single-user) data volumes.
- No columnstore compression or scan performance.
- If analytics volume grows, upgrade to Standard+ and re-enable columnstore —
  a config change, not a rewrite.
