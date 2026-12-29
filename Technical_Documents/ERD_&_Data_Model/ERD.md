# ERD & Data Model

**Product:** Open Chemistry Research Platform  
**Version:** 0.2  
**Status:** Draft  
**Database:** SQLite  
**Date:** 2026-12-29

## 1. Principles

- UUIDs identify entities. Names and paths are never permanent identifiers.
- File identity, content version and location are separate concepts.
- The core has no chemistry-specific tables. Plugins use namespaced metadata.
- Original files are never modified, moved or deleted.
- Note text lives in Markdown files, not only in the database.

## 2. Database Layout (ADR-002)

- **Project database** (provisionally `.ocrp/project.db`): the source of truth for one project. All tables in section 3 live here.
- **Application database:** a project index for search and listing. It also caches templates and plugins. It is rebuildable from project folders, template files and plugin manifests.
- Paths inside a project are relative to the project folder. Only external linked paths are absolute.

## 3. Entities

All tables have `id` (UUID), unless a composite key is stated. Timestamps are ISO 8601 text in UTC.

### 3.1 Project

| Table | Fields |
|---|---|
| Project (one row) | name, description, project_type, status, template_id, template_version, created_at, updated_at |

### 3.2 Files

| Table | Fields | Notes |
|---|---|---|
| File | display_name, created_at | Logical identity |
| FileVersion | file_id, checksum, checksum_algorithm, size_bytes, format, mime_type, detected_at | One observed content state. Checksum is null until computed |
| FileLocation | file_id, version_id, location_type (managed, linked), path, source_path, linked_folder_id, availability, last_verified_at | version_id is the content last seen there |
| LinkedFolder | path, last_scanned_at | External folder connected to the project |
| Category | name, parent_id | Virtual grouping, initially created from the template |
| FileCategory | file_id, category_id | Composite key |

Files with equal checksums are reported as possible duplicates, never merged automatically.

When content changes, a new FileVersion is created. Version 0.1 keeps the history of versions, **not their old content**.

### 3.3 Records

A record groups the files of one unit of work, such as a calculation, an experiment or a measurement.

| Table | Fields | Notes |
|---|---|---|
| Record | record_type, title, status, created_at, updated_at | record_type is namespaced, for example `chemistry.calculation` |
| RecordFile | record_id, file_id, role (input, output, support) | Composite key: record_id, file_id |

### 3.4 Parsing

| Table | Fields |
|---|---|
| ParserExecution | version_id, plugin_id, plugin_version, parser_id, status, parameters_json, started_at, completed_at, error_message |
| ExtractedMetadata | execution_id, namespace, key, value_json, data_type, unit |
| MetadataOverride | file_id, namespace, key, value_json, updated_at |

Re-parsing adds a new execution and never replaces earlier results. User corrections are stored in MetadataOverride and take priority for display.

### 3.5 Notes and Tags

| Table | Fields |
|---|---|
| Note | title, relative_path, content_hash, created_at, updated_at |
| NoteLink | note_id, target_type (file, record), target_id |
| Tag | name (unique) |
| EntityTag | tag_id, entity_type, entity_id |

A note with no NoteLink is a project note.

### 3.6 Progress and History

| Table | Fields |
|---|---|
| Milestone | title, description, status, position, target_date, completed_at |
| Task | title, description, status, priority, due_date, created_at, updated_at |
| TaskMilestone | task_id, milestone_id |
| ActivityLog | action, entity_type, entity_id, details_json, occurred_at |

A milestone is a project stage. Task and milestone statuses: pending, in_progress, blocked, completed, failed, redirected.

Automatic completion is only suggested; the user confirms it. ActivityLog is append-only and is not used to measure authorship or contribution.

### 3.7 Relationships

| Table | Fields |
|---|---|
| Relationship | source_type, source_id, target_type, target_id, relationship_type, description, created_at |

Entity types: file, file_version, record, note, task, milestone. Examples: derived_from, generated_by, calculated_from, measured_from, supersedes. Provenance of derived results points to a file_version.

### 3.8 Analyses

Results that the user derives from data, such as a fitted rate constant.

| Table | Fields | Notes |
|---|---|---|
| Analysis | record_id, analysis_type, tool_id, tool_version, parameters_json, results_json, created_at | A new run adds a new row |
| AnalysisInput | analysis_id, version_id | Composite key; the exact file versions used |

## 4. Diagram

```mermaid
erDiagram
    File ||--o{ FileVersion : has
    File ||--o{ FileLocation : stored_at
    FileVersion ||--o{ FileLocation : seen_at
    LinkedFolder |o--o{ FileLocation : contains
    File ||--o{ FileCategory : in
    Category ||--o{ FileCategory : groups
    Record ||--o{ RecordFile : has
    File ||--o{ RecordFile : part_of
    FileVersion ||--o{ ParserExecution : parsed_by
    ParserExecution ||--o{ ExtractedMetadata : produces
    File ||--o{ MetadataOverride : corrected_by
    Note ||--o{ NoteLink : links
    Tag ||--o{ EntityTag : labels
    Task ||--o{ TaskMilestone : in
    Record ||--o{ Analysis : has
    Analysis ||--o{ AnalysisInput : uses
    FileVersion ||--o{ AnalysisInput : input_to
    Milestone ||--o{ TaskMilestone : contains
```

## 5. Integrity Rules

1. SQLite foreign keys are enabled.
2. Polymorphic references (NoteLink, EntityTag, Relationship, ActivityLog) are validated by the application.
3. Deleting a database record never deletes an original file.
4. Deleting a managed copy requires explicit confirmation.
5. Operations on several related rows use transactions.
6. Schema changes use versioned migrations, per project database.

## 6. Indexing and Backup

- Index checksums, location paths, format, statuses and relationship endpoints.
- FTS5 covers names, notes and metadata. It can be rebuilt.
- Backups use a safe SQLite backup method and include managed files and notes. Linked files are not included unless the user chooses.
- Restoration must be tested.

## 7. Deferred

Subprojects, stored file content history, users, roles and contribution records.

## 8. Open Decisions

1. Migration tool.
2. Checksum algorithm.
3. Size threshold for suggesting a link.
4. How a renamed or moved linked file is re-identified.
