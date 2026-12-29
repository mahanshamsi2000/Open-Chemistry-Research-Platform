# ADR-004: User Interface Language

**Status:** Approved  
**Date:** 2026-12-29

## Context

The project targets an international community, while users may work with Persian notes and file paths.

## Decision

- Version 0.1 has an English interface only.
- Interface texts are kept in translation files from the start.
- Persian text in notes, names and file paths works correctly from version 0.1.

## Consequences

- A Persian, right-to-left interface can be added later.
- Tests must include non-ASCII paths and paths with spaces.
