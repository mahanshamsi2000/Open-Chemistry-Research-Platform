# Technical Architecture

**Product:** Open Chemistry Research Platform  
**Version:** 0.1  
**Status:** Initial Architecture Proposal  
**Date:** 2026-12-29

---

## 1. Architectural Vision

The application will use a modular, local-first desktop architecture built around a reusable, domain-independent Core Platform.

The architecture separates:

1. Desktop and operating system integration.
2. User interface and presentation.
3. Core application services.
4. Scientific processing and domain-specific plugins.
5. Local data storage and project files.

The initial implementation must remain simple enough for an individual developer while preserving clear extension points for future developers and scientific domains.

## 2. Proposed Technology Stack

| Layer | Technology | Responsibility |
|---|---|---|
| Desktop Framework | Tauri 2 | Desktop application and OS integration |
| Native Backend | Rust | Process supervision, secure system integration |
| Frontend | React | User interface |
| Frontend Language | TypeScript | Type-safe application logic |
| Frontend Build | Vite | Development and production builds |
| Scientific Backend | Python | Scientific processing and domain services |
| Backend API | JSON-RPC over process communication | Frontend-to-backend request handling through the native shell |
| Local Database | SQLite | Structured metadata and relationships |
| Notes | Markdown | Portable scientific notes |
| Project Metadata | YAML/JSON | Project and configuration definitions |
| Template Definitions | YAML/JSON | Reusable project templates |
| Search | SQLite FTS5 | Initial local full-text search |
| Version Control | Git | Source code and selected text-based research assets |

Technology choices are proposed architecture decisions and will be validated through implementation prototypes.

## 3. High-Level Architecture

The application consists of five major layers.

### Layer 1 — Desktop Shell

**Technology: Tauri 2 + Rust**

Responsibilities:

- Application lifecycle.
- Window and menu management.
- Operating system integration.
- File and directory selection.
- Process management.
- Communication with the Python backend.
- Application permissions and security boundaries.
- Packaging and distribution.

Rust should remain a relatively thin integration layer. Scientific domain logic should not be implemented here unless there is a clear technical reason.

### Layer 2 — User Interface

**Technology: React + TypeScript**

Responsibilities:

- Project dashboard.
- File browser.
- Scientific previews.
- Notes editor.
- Template selection.
- Task and milestone management.
- Search interface.
- Plugin and module presentation.

The frontend communicates with application services through a typed API client.

It must not directly access SQLite or implement scientific file parsers.

### Layer 3 — Core Application Services

**Technology: Python**

This layer contains domain-independent application functionality.

Initial services:

- Project Service
- File Management Service
- Metadata Service
- Note Service
- Relationship Service
- Search Service
- Template Service
- Plugin Registry
- Background Job Manager

These services should be organized as independent modules with clearly defined interfaces.

The Core must not require chemistry-specific libraries to perform its basic functions.

### Layer 4 — Scientific Plugins

Scientific plugins extend the core with domain-specific functionality.

Initial examples:

- XYZ Parser
- CIF Parser
- ORCA Parser
- Gaussian Parser
- CSV Data Handler
- Molecular Structure Visualization Adapter

Future examples:

- NMR and IR Spectroscopy
- Molecular Dynamics
- Crystallography
- Reaction Analysis
- Materials Science

Each plugin declares its capabilities, supported formats, version, dependencies, and integration interfaces.

### Layer 5 — Data and Storage

Initial components:

- SQLite database.
- Project directories.
- Original linked files.
- Managed project copies.
- Markdown notes.
- YAML/JSON configuration and templates.

The architecture must distinguish structured metadata from original scientific content.

---

## 4. Component Communication

The initial communication model is:

**React → Tauri Commands → Python Backend → Core Services / Plugins → SQLite and File System**

The Python backend runs as a supervised sidecar process.

Recommended initial communication:

- Tauri starts and supervises the Python process.
- The frontend invokes typed Tauri commands.
- Tauri forwards application requests to Python.
- Python processes requests and returns structured responses.
- Long-running operations report progress through events.
- Standard output is reserved for protocol messages; diagnostic logs use standard error.

A versioned JSON-RPC-style protocol over standard input/output is proposed for the MVP.

The communication contract must define:

- Request ID
- Method
- Parameters
- Response
- Error codes
- Protocol version
- Progress events
- Cancellation behavior where supported

This approach avoids requiring a permanently exposed local HTTP port in the initial architecture.

The protocol should be independent of React and Tauri so that other clients can eventually communicate with the reusable core.

---

## 5. Core Module Structure

The Python Core should initially follow a modular monolith architecture.

Suggested logical structure:

```text
core/
├── application/
│   ├── projects/
│   ├── files/
│   ├── notes/
│   ├── relationships/
│   ├── templates/
│   └── search/
│
├── domain/
│   ├── models/
│   ├── interfaces/
│   └── events/
│
├── infrastructure/
│   ├── database/
│   ├── filesystem/
│   ├── configuration/
│   └── logging/
│
├── plugins/
│   ├── registry/
│   ├── loader/
│   └── interfaces/
│
└── jobs/
    ├── manager/
    └── workers/
```

The modular monolith is intentional: it avoids premature microservice complexity while keeping boundaries clear enough for future extraction.

---

## 6. Plugin Architecture

### 6.1 Plugin Responsibilities

A plugin may provide:

- File parsers.
- Metadata extractors.
- Scientific validators.
- Visualization adapters.
- Scientific analysis tools.
- Workflow steps.
- Additional data models.
- User interface extensions through documented extension points.

### 6.2 Plugin Manifest

Each plugin should declare:

- Plugin ID
- Name and description
- Version
- Compatibility requirements
- Dependencies
- Supported file extensions and format signatures
- Capabilities
- Entry points
- Required permissions

### 6.3 Plugin Loading Strategy

For MVP:

- Begin with built-in plugins.
- Use a registry and explicit plugin interfaces.
- Avoid unrestricted execution of arbitrary third-party code.
- Validate plugin compatibility.
- Keep parsing and domain logic outside the Core.

Future releases may introduce external plugin installation, permission controls, isolation, and community distribution.

### 6.4 Plugin Independence

A plugin should depend on public Core interfaces rather than internal implementation details.

The Core should not import or require a specific chemistry plugin to start.

---

## 7. Data Architecture

### 7.1 SQLite

SQLite is the initial database.

- Each project keeps its own SQLite database inside its folder. It is the source of truth for that project.
- The application keeps a central index for cross-project search. It can be rebuilt from the projects at any time.
- Paths inside a project are stored relative to the project folder (see ADR-002).

It stores:

- In each project database: the data of that project, as defined in the ERD & Data Model document.
- In the application database: the project index and a cache of templates and plugins.

In version 0.1, background job status is kept in memory. Parsing results are recorded per execution.

The database should support schema migrations and stable internal IDs.

SQLite FTS5 is the proposed initial full-text search mechanism.

### 7.2 File Storage

The system supports two distinct storage modes.

**Managed Copies (default, ADR-001)**

- Adding a file copies it into the project.
- The original remains unchanged.
- The managed copy receives its own storage record.
- Both locations are connected through an explicit relationship.
- Checksums support integrity checks and duplicate detection.

Automatic synchronization between the two copies is not part of MVP.

**Linked Files**

- Suggested for large files; the user decides.
- Original files remain in their current locations.
- The database records their locations and metadata.
- The application does not modify the originals.

### 7.3 Project Directory

A default project structure may look like:

```text
Research_Project/
├── project.yaml
├── notes/
│   ├── research-notes.md
│   └── experiment-notes.md
├── data/
├── structures/
├── computational/
├── experimental/
├── publications/
└── reports/
```

This structure is a default template, not a mandatory layout.

Users must be able to customize it and connect existing directories.

### 7.4 Notes

Markdown files contain the actual note content.

SQLite stores note identifiers, titles, paths, tags, timestamps, and relationships.

The Core must not depend on Markdown-specific syntax for maintaining relationships.

### 7.5 Database Ownership

The Python backend is the initial owner of database operations.

Other application components must access structured data through defined service interfaces rather than opening the database independently.

This reduces concurrent-write and migration risks.

---

## 8. File Processing Architecture

File processing follows a pipeline:

1. Discover files.
2. Identify file signatures and formats.
3. Calculate checksums.
4. Match registered parsers.
5. Extract available metadata.
6. Validate extracted information.
7. Store metadata.
8. Create or update relationships.
9. Make results available to search and preview services.

Parser results must distinguish between:

- Successfully extracted information.
- Missing information.
- Unsupported features.
- Parsing errors.
- Warnings.

The original file must remain unchanged.

Parsing must happen in background jobs so that large files do not block the user interface.

---

## 9. Background Jobs

The Job Manager handles operations such as:

- Folder indexing.
- Metadata extraction.
- Checksum calculation.
- File parsing.
- Preview generation.
- Search indexing.
- Managed file copying.

Each job should expose:

- Job ID
- Job type
- Current status
- Progress when measurable
- Start and completion times
- Error information
- Cancellation support where practical

The initial implementation should use a lightweight local job system rather than an external distributed task queue.

---

## 10. Template Engine Architecture

The Template Engine is a Core service.

Templates are versioned, machine-readable definitions.

A template may specify:

- Project metadata.
- Folder structure.
- Tasks and milestones.
- Workflow stages.
- Required plugins.
- Metadata fields.
- Suggested outputs.
- Report definitions.

Template execution should use stable Core interfaces.

Templates must be editable and reusable after project creation.

Future compatibility and migration rules must be defined before introducing a public template repository.

---

## 11. Security and Reliability

Initial requirements:

- No mandatory cloud dependency.
- Explicit user approval for managed copies.
- No silent overwriting or deletion of original files.
- Scoped file access.
- Controlled plugin capabilities.
- Safe handling of malformed scientific files.
- Clear error reporting.
- Database transaction handling.
- Database migration support.
- Backup and recovery mechanisms.
- No sensitive research content in diagnostic logs by default.

Third-party plugins must be treated as potentially untrusted code.

Full plugin sandboxing is a future architecture requirement, not an assumption of the MVP.

---

## 12. Cross-Platform and Distribution

Target platforms:

- Linux
- Windows
- macOS

Tauri provides the desktop application framework.

The Python backend should run in a development environment during development and be packaged as a platform-specific executable for distribution.

The packaging process must account for:

- Python runtime.
- Scientific library dependencies.
- Platform-specific binaries.
- Plugin resources.
- Application data directories.
- Updates and compatibility.

Packaging and signing details will be developed during implementation.

---

## 13. Testing Strategy

### Core Tests

- Project creation and retrieval.
- Database migrations.
- File identity and checksum.
- Linked file behavior.
- Managed copy behavior.
- Note metadata and relationships.
- Template loading and validation.

### Parser Tests

- Valid scientific files.
- Incomplete files.
- Malformed files.
- Unsupported features.
- Large files.
- Expected metadata extraction.

### Integration Tests

- React-to-Tauri communication.
- Tauri-to-Python communication.
- Python-to-SQLite operations.
- Background job lifecycle.
- Error and process recovery.

### Platform Tests

Validate core file operations and application startup on Linux, Windows, and macOS.

---

## 14. Development Priorities

### Phase 1 — Architecture Foundation

- Tauri application shell.
- React and TypeScript frontend.
- Python sidecar.
- Communication protocol.
- SQLite initialization.
- Basic logging and error handling.

### Phase 2 — Core Services

- Project Service.
- File Management Service.
- Metadata Service.
- Note Service.
- Relationship Service.
- Template Service.

### Phase 3 — Scientific Plugins

- XYZ.
- CIF.
- ORCA.
- Gaussian.
- CSV.
- PDF preview integration.

### Phase 4 — User Experience

- Project dashboard.
- File browser.
- Notes editor.
- Scientific preview.
- Basic search.
- Template selection.

### Phase 5 — Reliability

- Background job management.
- Backup and recovery.
- Cross-platform validation.
- Packaging and release testing.

---

## 15. Architectural Decisions and Deferred Questions

| Decision | Current Direction |
|---|---|
| Desktop framework | Tauri 2 |
| Frontend | React + TypeScript |
| Build system | Vite |
| Native integration | Rust |
| Scientific backend | Python |
| Backend communication | Versioned JSON-RPC-style process protocol |
| Database | SQLite |
| Notes | Markdown files |
| Project configuration | YAML/JSON |
| Architecture style | Modular monolith |
| Extension model | Core + Plugins |
| Initial search | SQLite FTS5 |
| File handling | Managed copy by default, optional linking |
| Database layout | One per project + rebuildable central index |
| Plugin marketplace | Deferred |
| Multi-user synchronization | Deferred |

The following decisions require prototypes or dedicated ADRs:

1. Final Python process packaging solution.
2. Exact IPC protocol and process recovery behavior.
3. Python dependency management and distribution.
4. Scientific visualization library.
5. Detailed plugin interface and compatibility rules.
6. File watcher implementation.
7. Backup and recovery design.
8. Database schema and migration tooling.
9. Template schema validation.
10. Third-party plugin security model.

---

## 16. Architecture Success Criteria

The initial architecture is successful when:

- The desktop application starts independently of a cloud service.
- The React frontend communicates through documented interfaces.
- The Python backend can run independently of the desktop UI.
- Core services do not depend on chemistry-specific modules.
- Scientific parsers can be added without modifying unrelated Core services.
- Linked files and managed copies work safely.
- Notes remain accessible as ordinary Markdown files.
- SQLite data can be migrated and backed up.
- Background processing does not block the interface.
- The architecture can support additional scientific domains in future releases.

<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->

## Architecture Amendment: Scientific Data and Format Ecosystem

### 1. Design Principle

The architecture must support a large and continuously
expanding range of scientific formats, instruments, and
computational tools.

The Core Platform must not contain format-specific logic
for every scientific domain. Specialized interpretation
belongs to plugins.

### 2. Scientific Data Processing Pipeline

The architecture introduces the following logical pipeline:

1. File registration.
2. File identity and content fingerprinting.
3. Format detection.
4. Candidate parser selection.
5. Parsing and metadata extraction.
6. Validation and normalization.
7. Storage of extracted metadata and parser provenance.
8. Optional specialized preview or visualization.

Each stage must be independently extensible and capable
of reporting partial success or failure.

### 3. Format Detection Engine

Format detection must not rely exclusively on file extensions.

Detection may use:

- File extension.
- File signature or magic bytes.
- Header and internal content.
- Structural patterns.
- Known producer or instrument identifiers.
- Plugin-provided detection rules.

The detection result should include the identified format,
confidence or detection evidence where possible, and any
ambiguity between candidate formats.

Detection must never modify the original file.

### 4. Scientific Plugin Responsibilities

Plugins may provide one or more capabilities:

- Format detection.
- Parsing.
- Metadata extraction.
- Scientific validation.
- Specialized preview or visualization.
- Scientific calculations or analysis.
- Workflow integration.

Plugins must declare their supported formats and capabilities.
A plugin may support multiple formats, and a format may have
multiple candidate readers.

The Core Platform owns plugin discovery, registration,
compatibility checks, job coordination, and shared interfaces.

### 5. Unified Scientific Data Model

Plugins should map common information into shared structures
where appropriate, including:

- Source file and content version.
- Producer, instrument, or software.
- Experiment or calculation type.
- Acquisition or calculation date.
- Scientific methods and parameters.
- Measurements, values, and units.
- Molecular or material structures.
- Processing status and validation findings.

Domain-specific information must remain available through
namespaced plugin metadata rather than being discarded
or forced into unsuitable generic fields.

### 6. Unknown and Unsupported Formats

Unknown or unsupported files must remain first-class file
records in the platform.

The Core Platform must still support:

- Project association.
- Notes, tags, and descriptions.
- File location and integrity information.
- Generic preview when possible.
- Later parsing when a suitable plugin is installed.

Installing a plugin may trigger an optional re-analysis
of previously registered files. This must be an explicit,
traceable operation.

### 7. Processing Jobs

Parsing and scientific analysis must run as background jobs.

The job system should support:

- Progress reporting.
- Cancellation where supported.
- Structured errors and diagnostic logs.
- Retry policies where appropriate.
- Partial results.
- Parser and plugin version tracking.

Long-running scientific operations must not block the UI.

### 8. File Identity, Versions, and Provenance

Logical file identity, physical storage location, and file
content version must be treated as separate concepts.

A changed file must not silently replace the historical
content associated with earlier parsing results.

The architecture should support multiple locations,
checksums, content revisions, and traceable parser executions.

Linked files and managed copies must preserve the distinction
between the user's original files and application-managed data.

### 9. Security and Plugin Execution

Built-in plugins are the initial implementation priority.

Arbitrary third-party plugin installation and execution
must not be assumed safe. External plugin support requires
a separate security design, including permissions,
dependency handling, and an appropriate isolation strategy.

The MVP must not claim full sandboxing unless it is actually
implemented and tested.

### 10. Scientific Format Registry

A separate Scientific Data Format and Device Registry will
record:

- Format and file extensions.
- Producing software, instrument, or vendor.
- Scientific domain and data category.
- Detection and parsing capabilities.
- Available libraries or dependencies.
- Plugin ownership and version.
- Support status and known limitations.
- Test fixtures and validation status.

The registry is expected to evolve continuously.

### 11. MVP Boundary

The MVP will implement the extensible architecture and a
representative initial set of formats. It will not attempt
to support every instrument or scientific application.

Format support must be evaluated separately for detection,
parsing, metadata extraction, validation, and visualization.

<!-- END SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->
