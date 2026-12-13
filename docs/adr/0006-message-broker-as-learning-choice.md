# 6. Route events through a message broker, not API straight to Blob

Date: 2026-12-13

## Status

Accepted

## Context

The scraper could write GitHub events straight to Blob. Instead the design is
producer -> Event Hubs (Kafka) -> consumer -> Blob.

## Decision

Keep the broker between scraper and sink.

## Consequences

- Adds a decoupling buffer: producer and consumer scale and fail
  independently, events are replayable, and backpressure is handled.
- Mirrors the enterprise streaming pattern (AH Shadowcat) and teaches
  partitions, offsets, and consumer groups first-hand.
- Honest tradeoff: at this data volume a direct write would work. The broker
  is chosen for realism and learning, and it carries a cost (Event Hubs tier).
