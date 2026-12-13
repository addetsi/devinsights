# 1. Event Hubs Standard tier for the Kafka endpoint

Date: 2026-12-13

## Status

Accepted

## Context

The ingestion pipeline publishes and consumes GitHub events over the Kafka
protocol. Azure Event Hubs exposes a Kafka-compatible endpoint, which lets us
use standard Kafka client libraries without running our own broker. The Basic
tier does not support the Kafka endpoint, it is available only on Standard, Premium, and Dedicated tiers.

## Decision

Use Event Hubs **Standard** tier.

## Consequences

- The Kafka producer and consumer work unchanged against a managed endpoint;
  no broker to operate.
- Standard tier costs roughly €22/month, the largest single line item in the
  budget. This is controlled by tearing the environment down (`terraform
  destroy`) when not actively developing.
- If cost ever needs to drop further, the alternative is to abandon the Kafka
  protocol and use Event Hubs' native AMQP SDK, which Basic supports — at the
  cost of rewriting the producer/consumer and losing Kafka portability.
