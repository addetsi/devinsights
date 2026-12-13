# 5. Azure SQL (Basic) as the warehouse, not Databricks

Date: 2026-12-13

## Status

Accepted

## Context

The medallion layers (bronze/silver/gold) and dbt need a store and compute.
Databricks/Spark is the heavyweight, lakehouse-scale alternative.

## Decision

Use Azure SQL Basic with the dbt-sqlserver adapter.

## Consequences

- Cheap, simple, SQL-native; dbt runs against it directly.
- No Spark, notebooks, or lakehouse scale — fine for one user's GitHub data.
- Databricks is tracked as a separate project (DataForge), not bolted on here.
- Revisit only if data volume or transform complexity demands distributed
  compute.
