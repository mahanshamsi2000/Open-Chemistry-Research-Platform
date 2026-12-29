# ADR-001: Default File Storage Mode

**Status:** Approved  
**Date:** 2026-12-29

## Context

The project is the central unit of the application, so it should stay complete and portable. The current PRD makes linking the default and copying optional.

## Alternatives

1. **Copy into the project folder.** Complete and portable, but uses more disk space.
2. **Link to the original location.** Saves space, but breaks when the original is moved or deleted.

## Decision

- Adding a file copies it into the project folder by default.
- For large files, the application suggests linking instead. The user decides.
- The original file is never modified, moved or deleted.

## Consequences

- Two copies may diverge. They are not synchronized automatically.
- Linked files need missing-file detection and relinking.
- A project with linked files is not fully portable, and the user must be told.
- The PRD, ERD and Technical Architecture must be updated.

## Open

- The size threshold for "large" files (it should be configurable).
