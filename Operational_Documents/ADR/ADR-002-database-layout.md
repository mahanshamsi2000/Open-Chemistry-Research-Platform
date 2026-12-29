# ADR-002: Database Layout

**Status:** Approved  
**Date:** 2026-12-29

## Context

A project must be portable as a folder, and users need to search across projects.

## Alternatives

1. One database for the whole workspace: easy search, but moving a project needs export.
2. One database per project: portable, but cross-project search is harder.
3. One database per project plus a central index.

## Decision

Option 3.

- Each project database (provisionally `.ocrp/project.db`) is the source of truth.
- The central index only speeds up search and listing, and can be rebuilt.
- Paths inside a project are relative.

## Consequences

- Schema migrations run per project database.
- The central index can be stale and needs a rebuild operation.
- A file used in two projects is copied or linked into each.
- Cross-project relationships need globally unique IDs (UUIDs).
- SQLite files in cloud-synced or network folders risk corruption.
