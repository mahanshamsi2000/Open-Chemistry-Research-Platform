# Software Requirements Specification

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

## 1. Scope

Testable requirements for version 0.1. Product goals are in the PRD, data in the ERD, formats in the Parser Registry. FR numbers refer to the PRD.

## 2. Operating Environment

- Desktop application for Linux, Windows and macOS. Single user, offline.
- No server, account or AI service is required.

## 3. Functional Requirements

| ID | Requirement | Acceptance criterion | PRD |
|---|---|---|---|
| SR-01 | Create a project, empty or from a template | The project folder and database exist and reopen correctly | FR-001, FR-015 |
| SR-02 | Add files by copying | The copy has the same checksum; the original is unchanged | FR-003, FR-005 |
| SR-03 | Link files and folders | Nothing is moved or copied; a missing file is marked unavailable | FR-002, FR-004 |
| SR-04 | Categorize files | A file can be in several categories without moving on disk | |
| SR-05 | Detect formats | Formats in the Parser Registry are recognized; others are `unknown` | FR-006 |
| SR-06 | Extract and correct metadata | A user correction survives re-parsing | FR-007, FR-008 |
| SR-07 | Group files into records | Input and output files of one calculation appear together | FR-012 |
| SR-08 | Write notes | Notes are Markdown files, linked to the project, a file or a record | FR-009, FR-010, FR-022 |
| SR-09 | Manage stages and tasks | All ERD statuses are available; completion suggestions need confirmation | FR-011 |
| SR-10 | Record history | Adding, changing and status actions appear in the activity log | FR-021 |
| SR-11 | Search | Names, notes and metadata are found, including Persian text | FR-019 |
| SR-12 | Preview files | Text, Markdown, CSV and PDF open inside the application | FR-013 |
| SR-13 | View structures | CIF, XYZ and QE structures show atoms and, if periodic, the cell | FR-014 |
| SR-14 | Back up and restore | A restored project has the same records and managed files | FR-024 |
| SR-15 | Edit and save templates | A saved template creates a new project with the same categories and stages | FR-016 |
| SR-16 | Load built-in plugins | Removing a plugin does not prevent projects from opening | FR-017, FR-018 |
| SR-17 | Compare calculations | Selected calculations appear in one table; differing settings are highlighted | FR-026 |
| SR-18 | Report duplicate files | Files with equal checksums are listed; nothing is merged or deleted automatically | FR-027 |
| SR-19 | Analyze kinetics from CSV | For selected data, C/C0 and a pseudo-first-order k with R² are shown, and experiments can be compared | FR-028 |

## 4. Non-Functional Requirements

Numbers are proposed targets, to be checked with a prototype.

| ID | Requirement |
|---|---|
| NR-01 | The interface stays responsive during copying, hashing and parsing |
| NR-02 | A project with 10,000 files opens in under 3 seconds on a typical laptop |
| NR-03 | A search in that project returns in under 1 second |
| NR-04 | An interrupted operation leaves the database consistent |
| NR-05 | Paths with spaces and non-ASCII characters work on all platforms |
| NR-06 | Interface texts are in translation files |
| NR-07 | Folders such as `.venv`, `__pycache__` and `.git` are ignored by default, and the list is editable |
| NR-08 | No data leaves the computer without an explicit user action |

## 5. Constraints

- License: Apache-2.0 (ADR-003).
- Third-party plugins are not loaded in version 0.1.
