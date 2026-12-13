# 7. Scrape GitHub with per_page=100 and full pagination

Date: 2026-12-13

## Status

Accepted

## Context

The GitHub REST API caps page size at 100 items and paginates the rest.
Scraping many repos and events must walk every page.

## Decision

Request per_page=100 and paginate until exhausted, using an authenticated
token.

## Consequences

- Fewer requests against the hard ceiling; complete result sets.
- A pagination loop to maintain.
- Authentication matters: unauthenticated requests throttle at 60/hour, which
  previously caused a silent partial scrape (only ~11 repos). The token is now
  fetched via get_secret so the scrape is always authenticated.
