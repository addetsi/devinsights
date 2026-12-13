# 10. Managed identity for all secret access

Date: 2026-12-13

## Status

Accepted

## Context

Deployed services need credentials for Key Vault, SQL, and ACR. Storing those
credentials anywhere creates a secret-zero problem (the secret that unlocks
the other secrets).

## Decision

Use a user-assigned managed identity. DefaultAzureCredential resolves it via
AZURE_CLIENT_ID; access is granted by RBAC roles (Key Vault Secrets User,
AcrPull). No secrets live in code or images.

## Consequences

- Zero stored credentials in the deployed app; Azure issues and rotates
  short-lived tokens.
- Local development falls back to .env via the get_secret precedence
  (env var first, Key Vault second).
- The same pattern carries to Kubernetes via workload identity.
- Slightly more Terraform setup (the identity and its role assignments).
