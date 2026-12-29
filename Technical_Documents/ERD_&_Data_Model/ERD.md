# ERD & Data Model

**Product:** Open Chemistry Research Platform  
**Version:** 0.1  
**Status:** Initial Data Model Proposal  
**Database:** SQLite  
**Date:** 2026-12-29

---

## 1. Design Objectives

The data model must:

- Support the MVP without unnecessary complexity.
- Separate Core entities from scientific domain-specific data.
- Support linked files and managed copies.
- Preserve file identity and provenance.
- Support relationships between projects, files, notes, and scientific records.
- Store note content as portable Markdown files.
- Support extensible templates and plugins.
- Allow future collaboration and multi-user functionality.
- Support database migrations and long-term compatibility.

The initial model uses a relational database with explicit relationship tables.

---

## 2. Data Architecture Principles

### 2.1 Core vs. Domain Data

Core entities include:

- Projects
- Files
- File Locations
- Notes
- Tasks
- Milestones
- Templates
- Plugins
- Relationships

Scientific plugins may introduce specialized entities and metadata.

For example, an ORCA plugin may define computational calculation metadata, while a spectroscopy plugin may define spectrum-specific properties.

The Core must not require these specialized entities.

### 2.2 Stable Identifiers

All major entities use internal UUID identifiers.

File names and filesystem paths are not permanent identifiers.

### 2.3 Separation of Content and Metadata

- SQLite stores structured application metadata.
- Markdown files store note content.
- Original scientific files remain in their original locations.
- Managed copies are stored inside project-managed storage.
- JSON/YAML files store project and template definitions where appropriate.

### 2.5 Database Layout

- Each project keeps its own SQLite database inside its folder. It is the source of truth for that project.
- The application keeps a central index for cross-project search. It can be rebuilt from the projects at any time.
- Paths inside a project are stored relative to the project folder (see ADR-002).

### 2.4 Explicit Relationships

Relationships must be represented explicitly rather than inferred only from file names or folder structures.

---

## 3. Core Entities

### 3.1 Project

Represents a research project.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| name | TEXT | Project name |
| description | TEXT | Project description |
| project_type | TEXT | Project classification |
| status | TEXT | Active, archived, completed |
| template_id | TEXT / NULL | Source template |
| created_at | TEXT | Creation timestamp |
| updated_at | TEXT | Last update |

### 3.2 File Record

Represents a logical file known to the application, independently of its physical locations.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| display_name | TEXT | Display name |
| detected_format | TEXT | Detected format |
| mime_type | TEXT / NULL | MIME type |
| size_bytes | INTEGER | File size |
| checksum | TEXT / NULL | Content checksum |
| checksum_algorithm | TEXT / NULL | Hash algorithm |
| created_at | TEXT | Record creation |
| updated_at | TEXT | Record update |
| indexing_status | TEXT | Current processing status |

A File Record does not represent a single filesystem path.

### 3.3 File Location

Represents a physical or logical location of a file.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| file_id | TEXT | Related File Record |
| location_type | TEXT | linked or managed |
| uri | TEXT | File location |
| project_id | TEXT / NULL | Owning project for managed copies |
| availability_status | TEXT | Available, missing, inaccessible |
| last_verified_at | TEXT / NULL | Last verification |
| created_at | TEXT | Creation timestamp |

A single File Record may have multiple File Locations.

Linked locations reference existing files. Managed locations reference copies controlled by the application.

### 3.4 Project File

Associates files with projects.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| project_id | TEXT | Project |
| file_id | TEXT | File Record |
| role | TEXT / NULL | Optional project-specific role |
| added_at | TEXT | Association timestamp |

Each project database holds its own file records. A file used in two projects is copied or linked into each. This table is to be removed in the next data model revision.

### 3.5 Note

Stores metadata for a Markdown document.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| title | TEXT | Note title |
| relative_path | TEXT | Markdown file path |
| content_hash | TEXT / NULL | Content checksum |
| created_at | TEXT | Creation timestamp |
| updated_at | TEXT | Last update |

The Markdown document contains the actual note content.

The database must not be the only storage location for note text.

### 3.6 Task

Represents a research activity.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| project_id | TEXT | Parent project |
| title | TEXT | Task title |
| description | TEXT | Task description |
| status | TEXT | Pending, in_progress, completed, failed, stopped |
| priority | TEXT | Priority |
| due_date | TEXT / NULL | Deadline |
| created_at | TEXT | Creation timestamp |
| updated_at | TEXT | Last update |

### 3.7 Milestone

Represents a significant project achievement or stage.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| project_id | TEXT | Parent project |
| title | TEXT | Milestone title |
| description | TEXT | Description |
| status | TEXT | Pending, in_progress, completed, blocked |
| target_date | TEXT / NULL | Planned date |
| completed_at | TEXT / NULL | Completion date |

Tasks may be associated with milestones through an explicit association table.

### 3.8 Template

Stores reusable project template definitions.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| name | TEXT | Template name |
| description | TEXT | Description |
| category | TEXT | Template category |
| version | TEXT | Template version |
| definition_path | TEXT | JSON/YAML definition |
| source_type | TEXT | Official, community, personal |
| created_at | TEXT | Creation timestamp |
| updated_at | TEXT | Last update |

Template definitions must be versioned and validated against a documented schema.

### 3.9 Plugin

Represents an installed or registered plugin.

| Field | Type | Description |
|---|---|---|
| id | TEXT | Stable plugin identifier |
| name | TEXT | Plugin name |
| version | TEXT | Installed version |
| plugin_type | TEXT | Built-in or external |
| status | TEXT | Enabled, disabled, unavailable |
| manifest_path | TEXT | Manifest location |
| registered_at | TEXT | Registration timestamp |

Plugin dependencies and supported capabilities belong in the plugin manifest and registry.

### 3.10 Relationship

Represents explicit relationships between application entities.

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| source_type | TEXT | Source entity type |
| source_id | TEXT | Source entity ID |
| target_type | TEXT | Target entity type |
| target_id | TEXT | Target entity ID |
| relationship_type | TEXT | Relationship classification |
| description | TEXT / NULL | Optional explanation |
| created_at | TEXT | Creation timestamp |

Examples:

- File A is the input of File B.
- File B is the output of File A.
- Note A describes File B.
- File A was generated from a calculation.
- File C is a Supporting Information document for File D.

The application must validate that referenced entities exist.

---

## 4. Additional Supporting Entities

### 4.1 Tag and Entity Tag

Tags should be reusable and independent of specific entity types.

Suggested tables:

- `tags`
- `entity_tags`

This enables tagging projects, files, notes, and other supported entities.

### 4.2 File Metadata

Scientific metadata should be stored separately from basic File Record properties.

Suggested fields:

| Field | Type | Description |
|---|---|---|
| id | TEXT / UUID | Primary key |
| file_id | TEXT | Related file |
| namespace | TEXT | Plugin or metadata namespace |
| metadata_key | TEXT | Metadata field |
| value_json | TEXT | Serialized value |
| parser_plugin_id | TEXT / NULL | Source parser |
| parser_version | TEXT / NULL | Parser version |
| extracted_at | TEXT | Extraction timestamp |

Example namespaces:

- `chemistry.structure`
- `chemistry.computational`
- `chemistry.spectroscopy`

Frequently queried scientific fields may later be promoted to dedicated indexed columns or extension tables.

### 4.3 Parser Execution History

A parser execution record helps maintain traceability.

Suggested fields:

- id
- file_id
- plugin_id
- plugin_version
- status
- started_at
- completed_at
- error_message

This allows the system to distinguish between original file content and information extracted by a particular parser version.

### 4.4 Task-Milestone Association

Suggested table:

`task_milestones`

Fields:

- task_id
- milestone_id

This supports multiple tasks per milestone and flexible workflow organization.

### 4.5 Template Dependencies

Template definitions may declare required plugins.

These dependencies must be validated before project creation.

The initial implementation may store dependencies inside the template definition rather than creating a separate database table.

---

## 5. Entity Relationship Diagram

The following diagram illustrates the main Core relationships.

```mermaid
erDiagram
    PROJECT ||--o{ PROJECT_FILE : contains
    FILE_RECORD ||--o{ PROJECT_FILE : associated_with
    FILE_RECORD ||--o{ FILE_LOCATION : has
    PROJECT ||--o{ TASK : contains
    PROJECT ||--o{ MILESTONE : defines
    TASK }o--o{ MILESTONE : contributes_to
    TEMPLATE o|--o{ PROJECT : initializes
    FILE_RECORD ||--o{ FILE_METADATA : describes
    FILE_RECORD ||--o{ PARSER_RUN : processed_by
    PLUGIN ||--o{ PARSER_RUN : executes
    NOTE ||--o{ ENTITY_RELATIONSHIP : participates
    FILE_RECORD ||--o{ ENTITY_RELATIONSHIP : participates
    PROJECT ||--o{ ENTITY_RELATIONSHIP : participates
    TAG ||--o{ ENTITY_TAG : labels
```

The `ENTITY_RELATIONSHIP` table provides flexible connections between supported entity types. The diagram shows its conceptual role; actual database constraints and validation rules will be defined in implementation.

---

## 6. File Identity and Managed Copy Model

File identity and file location must remain separate.

Example:

A researcher indexes an existing ORCA output file.

1. The application creates a File Record.
2. By default the file is copied into the project (a `managed` location). For large files the user may link it instead.
3. The file is associated with a research project.
4. The original path is recorded as the source of the copy.
5. A linked file has a `linked` location only.
6. Locations share one File Record only when one is a copy of the other.

If the original file later changes, the application must detect the checksum difference and report the changed state.

The system must not silently overwrite the managed copy.

If the contents diverge, the application must preserve enough information to represent the distinct file states. A later versioning design may introduce separate file revisions or artifact records.

---

## 7. Data Integrity Rules

1. Every primary entity must have a stable identifier.
2. Foreign key constraints must be enabled in SQLite.
3. Deletion behavior must be explicitly defined for each relationship.
4. Original files must never be deleted as a side effect of deleting a database record.
5. Managed file deletion must require an explicit operation and confirmation.
6. File checksums must include their algorithm.
7. Metadata extraction must record its parser source and version.
8. Relationship records must reference valid entities.
9. Database operations involving multiple related records must use transactions.
10. Database schema changes must use versioned migrations.

---

## 8. Database Indexing

Initial indexes should include:

- Project IDs and statuses.
- File checksums.
- File format and indexing status.
- File location references.
- Project-file associations.
- Note paths and titles.
- Task project IDs and statuses.
- Milestone project IDs.
- Relationship source and target identifiers.
- Metadata namespace and keys.
- Parser execution status.

SQLite FTS5 should support initial full-text search across indexed text fields and note content.

Search indexing must be rebuildable from source data.

---

## 9. Extensibility Strategy

The data model must support additional scientific domains without changing existing Core tables for every new plugin.

Recommended extension mechanisms:

- Namespaced metadata.
- Plugin-defined schemas.
- Plugin-specific extension tables when appropriate.
- Generic relationships between registered entity types.
- Versioned plugin manifests.

JSON metadata should not replace relational structure for core entities.

Large or frequently queried scientific datasets should use appropriate structured tables or specialized storage rather than one oversized JSON field.

---

## 10. Future Collaboration Support

The MVP is individual-first.

However, future collaboration may require:

- User
- Organization
- Membership
- Role
- Permission
- Project Membership
- Activity Record
- Contribution Record

These entities are intentionally deferred.

The initial schema should use stable identifiers and avoid assumptions that a project can only ever belong to one person.

Activity logging must be privacy-conscious and should not be used to infer scientific contribution or authorship automatically.

---

## 11. Migration and Backup

- Use a versioned database migration system.
- Never modify an existing schema without a migration.
- Back up SQLite consistently, using a safe backup mechanism.
- Keep Markdown and project files included in the backup strategy.
- Document the relationship between database records and physical files.
- Test restoration, not only backup creation.

---

## 12. Open Decisions for Implementation

1. UUID generation library and representation.
2. Exact SQLite migration tooling.
3. Final file checksum algorithm.
4. File revision and divergent-copy model.
5. Metadata serialization and validation rules.
6. Entity relationship validation strategy.
7. Markdown note path conventions.
8. Backup and restore implementation.
9. Plugin-specific extension schema strategy.
10. Search indexing and rebuild strategy.

---

## 13. Data Model Success Criteria

The initial model is successful when:

- Projects can be created and retrieved.
- Each project can be opened on its own, and the central index can be rebuilt.
- Original and managed file locations are represented independently.
- Checksums and file metadata are stored correctly.
- Notes remain accessible as Markdown files.
- Tasks and milestones can be associated.
- Relationships between research entities can be recorded.
- Plugin-specific metadata can be added without modifying Core entity definitions.
- Database migrations preserve existing data.
- Backup and restoration can recover the database and associated project content.

<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->

## Data Model Amendment: Scientific Files, Content Versions, and Parsing

### 1. Separate File Identity, Content, and Location

The data model must distinguish three concepts:

- **File Record:** the logical file known to the application.
- **File Content Version:** a specific immutable state of
  that file's content, identified by checksum when possible.
- **File Location:** a physical location where a content
  version is or was available.

This separation prevents a changed file from silently
overwriting the scientific meaning of an earlier version.

A File Record may have multiple locations and multiple
content versions. A location may be linked to an external
file or refer to an application-managed copy.

### 2. Scientific Format Information

The model should support format information independently
from file identity.

Suggested fields include:

- Detected format identifier.
- File extension and detected media type.
- Producer software, instrument, or vendor.
- Scientific domain and data category.
- Detection method and evidence.
- Detection confidence, when available.
- Detection timestamp and detector version.

A file may have an unknown or ambiguous format.

### 3. Parser Execution

Introduce a parser execution record to preserve the history
of scientific interpretation.

Suggested entity: `ParserExecution`

Suggested fields:

- Parser execution ID.
- File content version ID.
- Plugin ID and plugin version.
- Parser ID and parser version.
- Start and completion timestamps.
- Execution status.
- Error and diagnostic information.
- Output metadata reference.
- Processing configuration or relevant parameters.

Repeated parsing must create traceable execution records
rather than silently replacing previous results.

### 4. Extracted Metadata

Extracted scientific metadata should be stored separately
from the original file and linked to its content version
and parser execution.

Suggested entity: `ExtractedMetadata`

Suggested fields:

- Metadata ID.
- File content version ID.
- Parser execution ID.
- Metadata namespace.
- Metadata key and value.
- Data type.
- Unit, when applicable.
- Scientific context.
- Extraction provenance.

Common metadata may be normalized into shared structures.
Specialized information should remain available through
plugin-specific namespaces.

### 5. Format and Plugin Registry

The model should accommodate registry records for:

- Scientific formats.
- Producers, instruments, and software.
- Plugins and plugin versions.
- Parser implementations.
- Supported format and capability relationships.

The registry may initially be implemented using versioned
plugin manifests and application-managed definitions.
It does not require every registry item to become a database
table in the MVP.

### 6. Relationships and Provenance

Relationships should be capable of connecting projects,
files, content versions, parser executions, experiments,
calculations, structures, and scientific results.

Examples include:

- derived_from
- analyzed_by
- generated_by
- measured_from
- calculated_from
- represents
- supersedes

Generic polymorphic relationships require application-level
reference validation unless implemented through a more
strictly typed relational design.

### 7. Unknown Formats

A file record must be valid even when no format or parser
can be identified.

Format detection and parser availability must therefore
not be mandatory foreign-key dependencies for file creation.

A later plugin installation may enable new parser executions
for existing file content versions.

### 8. Migration and Implementation Boundary

The existing Project, File Record, File Location, File Metadata,
Parser Execution History, Plugin, and Relationship concepts
remain valid as initial foundations.

Before database implementation, the detailed schema must
resolve the relationship between File Record, File Content
Version, and File Location.

The MVP should implement the smallest reliable version of
this model, while preserving migration paths for richer
provenance and scientific metadata.

<!-- END SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->
