# 2. Consumer SAS policy requires Manage rights

Date: 2026-12-13

## Status

Accepted

## Context

The Kafka consumer authenticates to Event Hubs with a SAS policy. Granting it
Listen only produced TOPIC_AUTHORIZATION_FAILED, because Kafka consumer-group
coordination needs more than read. Granting Manage alone failed with
InvalidCombinationOfRights: Event Hubs requires Manage to also include Listen
and Send.

## Decision

Grant the consumer policy Listen + Send + Manage together.

## Consequences

- The consumer works, but this breaks least privilege — it can now also send.
- Acceptable for a single-tenant personal project; recorded as a conscious
  tradeoff, not an oversight.
- The production-correct path is data-plane RBAC via managed identity (Azure
  Event Hubs Data Receiver), which scopes receive without send. Deferred to
  keep the consumer on a simple connection string for now.
