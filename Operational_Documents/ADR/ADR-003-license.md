# ADR-003: Open-Source License

**Status:** Approved  
**Date:** 2026-12-29

## Context

The core should be easy for other developers to use and extend.

## Alternatives

- **Apache-2.0:** permissive, with an explicit patent grant.
- **BSD-3-Clause:** permissive and short, without an explicit patent grant.
- **GPL-3.0:** distributed modified versions must stay open source.

## Decision

Apache-2.0.

## Consequences

- Others may use the code in closed-source software.
- License compatibility of every dependency must be checked before it is added.
