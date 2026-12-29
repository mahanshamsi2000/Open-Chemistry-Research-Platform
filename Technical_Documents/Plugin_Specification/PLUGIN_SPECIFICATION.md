# Plugin Specification

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

## 1. Scope

Version 0.1 loads built-in Python plugins only. The API is unstable until two different plugins use it.

## 2. Rules

- The core starts without any chemistry plugin.
- Plugins use only the public core interfaces.
- Plugins read files and return data. They do not write to the database or change files.
- Plugins do not add interface code in version 0.1. The application displays standard data types.

## 3. Manifest

```json
{
  "id": "ocrp.qe",
  "name": "Quantum ESPRESSO",
  "version": "0.1.0",
  "api_version": "0.1",
  "namespace": "qe",
  "parsers": [
    {"id": "qe.pw_output", "extensions": [".out"], "entry_point": "ocrp_qe.pw_output:Parser"}
  ],
  "dependencies": [],
  "permissions": ["read_files"]
}
```

Extensions are hints only. Detection is based on content. In version 0.1 permissions are declarations; they are not enforced by a sandbox.

## 4. Parser Interface

```python
class Parser(Protocol):
    def detect(self, path: Path, head: bytes) -> bool: ...
    def parse(self, path: Path) -> ParseResult: ...
```

## 5. ParseResult

| Field | Content |
|---|---|
| status | success, partial, failed |
| metadata | List of key, value, data type, unit |
| structures | Atoms, positions, cell, periodicity |
| tables | Column names, units, rows |
| series | x and y values with labels and units |
| warnings | Messages for the user |
| suggested_category | Optional category name |

`status` describes parsing. The result of a calculation is metadata, such as `run_status`.

## 6. Errors

- An exception in a plugin is caught and recorded in ParserExecution.
- One failing plugin does not stop other files.
- A plugin with an incompatible api_version is not loaded, and the user is told.

## 7. Tests

Each parser has tests with files from the Sample Dataset and expected values.

## 8. Deferred

Third-party installation, sandboxing, user interface extensions, custom data models, workflow steps, marketplace.

## 9. Open Decisions

1. Minimum Python version.
2. Discovery method for external plugins.
