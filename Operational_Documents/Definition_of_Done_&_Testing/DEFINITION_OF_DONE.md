# Definition of Done & Testing

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-30

## 1. Definition of Done

A change is done when:

- It meets the acceptance criterion of its SRS requirement.
- It has tests, and all tests pass.
- It works with paths that contain spaces and Persian text.
- It never modifies original user files.
- Affected documents are updated; important decisions have an ADR.
- New dependencies are compatible with Apache-2.0.
- No unpublished or private data is committed without permission.

## 2. Test Levels

| Level | Covers |
|---|---|
| Unit | Core services and parsers |
| Integration | Database, file system, application to Python communication |
| Data safety | Checksums, interrupted copy, backup and restore, migrations |
| Manual | Main flows of the wireframes |

pytest is proposed for Python. Frontend and end-to-end tools are decided with the first interface code.

## 3. Test Data

Parser tests compare results with the expected values in the Sample Dataset. A reported parser bug gets a sample and a test.

## 4. Continuous Integration

Proposed: run tests on Linux, Windows and macOS for every push.

## 5. Release 0.1 Criteria

- All SRS requirements pass, or are explicitly moved to a later version.
- One computational and one experimental project are completed in the application.
- Backup and restore are verified on each platform.
- Installation and user guides exist.
