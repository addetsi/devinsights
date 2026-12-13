# 9. Storage accounts left on public network access

Date: 2026-12-13

## Status

Accepted

## Context

Both the Terraform state storage and the data storage default to public
network access. An attempt to firewall them to a single IP broke access after
terraform plan/apply — the Terraform backend and deploying clients could no
longer reach the account.

## Decision

Leave storage network access public for now, secured by keys/RBAC rather than
a network firewall.

## Consequences

- Accounts are reachable from the internet, though authentication is still
  required — this is a known security gap, recorded deliberately.
- The proper fix is private endpoints / VNet integration, or firewall rules
  that include the Terraform runner and Container Apps outbound IPs. Deferred
  because it needs careful coordination of every client IP.
