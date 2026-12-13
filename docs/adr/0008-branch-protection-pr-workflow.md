# 8. Protected main with a PR-only workflow

Date: 2026-12-13

## Status

Accepted

## Context

DevInsights is solo-developed, but the goal is to practice enterprise
delivery discipline rather than push straight to main.

## Decision

Protect `main`: no direct pushes, every change via a branch and PR with
passing CI before merge. The repo owner (admin) can override in emergencies.

## Consequences

- Every change is CI-gated and leaves a reviewable history; releases are
  versioned with tags.
- Adds friction for a solo developer (branch + PR for each change).
- The admin override exists but is used sparingly, by choice. This mirrors the
  real team workflow at AH/ING.
