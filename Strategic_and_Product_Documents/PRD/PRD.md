# Product Requirements Document (PRD)

**Product:** Open Chemistry Research Platform  
**Document:** Product Requirements Document  
**Version:** 1.0  
**Status:** Approved Product Direction — Pending Technical Validation  
**Date:** 2026-12-29  
**Target:** Cross-platform Desktop Application  
**License:** Apache-2.0 (ADR-003)

---

## 1. Product Overview

### 1.1 Vision

Build an open-source, local-first scientific workspace that helps researchers organize, manage, analyze, and connect their research projects, scientific files, experiments, computational results, and scientific knowledge.

The initial domain is experimental and computational chemistry. However, the core architecture must remain independent of any specific scientific discipline so that other research domains can build upon it.

### 1.2 Mission

Provide researchers with an integrated, extensible, and user-controlled environment for managing the complete lifecycle of scientific research.

### 1.3 Product Positioning

The product is not intended to be merely an Electronic Lab Notebook (ELN), a file manager, or a general project management application.

It combines:

- Scientific Data Management
- Research Project Management
- Scientific Knowledge Management
- Scientific Workflow Management
- Scientific File Analysis
- Extensible Domain-Specific Tools

### 1.4 Core Value Proposition

A unified scientific workspace that connects research activities, data, files, results, and knowledge while preserving local ownership and supporting future extensibility.

---

## 2. Target Users

### Primary Users

1. Experimental Chemists
2. Computational Chemists
3. Academic Researchers
4. Graduate Students
5. Research Scientists

### Secondary Users

- Laboratory Managers
- Principal Investigators
- Research Groups
- Scientific Software Developers
- Researchers in other scientific disciplines

### Usage Model

The initial product is individual-first.

However, the architecture must support future collaboration, multiple users, roles, permissions, and shared projects without requiring a complete redesign.

---

## 3. Product Principles

The following principles guide all product and technical decisions.

1. **Local-first:** Core functionality must work without cloud services.
2. **User Data Ownership:** Users retain control over their files and research data.
3. **Non-destructive Operations:** Original files must never be modified, moved, or deleted without explicit permission.
4. **Open Standards:** Prefer documented and interoperable data formats.
5. **Modular Architecture:** Domain-specific functionality belongs in plugins.
6. **Reusable Core:** The core must be usable independently of chemistry.
7. **Traceability:** Scientific data and derived information must retain their sources and relationships.
8. **Reproducibility:** Preserve relevant methods, parameters, versions, and provenance.
9. **Optional AI:** AI must never be a mandatory dependency for core functionality.
10. **Progressive Complexity:** Start with a manageable MVP and expand incrementally.
11. **Cross-platform Support:** Target Linux, Windows, and macOS.
12. **Extensibility:** Support future modules, plugins, templates, and alternative implementations.

---

## 4. Product Architecture Concept

The product follows a **Core Platform + Scientific Plugins** architecture.

### 4.1 Core Platform

The Core provides domain-independent services:

- Project Engine
- Template Engine
- Data Engine
- File Management Engine
- Workflow Engine
- Knowledge Engine
- Search Engine
- Plugin Manager
- Permission and Identity Foundation

The core must not depend on chemistry-specific parsers or scientific assumptions.

### 4.2 Scientific Plugins

Plugins provide specialized capabilities, including:

- Experimental Chemistry
- Computational Chemistry
- Quantum Chemistry
- Molecular Dynamics
- Spectroscopy
- Crystallography
- Reaction Analysis
- Materials Science

Each plugin is responsible for understanding its domain-specific formats, metadata, analysis rules, and workflows.

### 4.3 Plugin Independence

The plugin architecture should provide:

- Defined plugin interfaces and capabilities
- Version and dependency declarations
- Compatibility checking
- Explicit registration of supported file formats
- Controlled access to core services
- Plugin lifecycle management
- Future support for third-party plugins

Plugin isolation and security requirements will be specified in the technical design. Full sandboxing is not an MVP requirement.

---

## 5. Main Product Modules

The following modules define the long-term product scope. Not all are included in the MVP.

### 5.1 Scientific File Manager

- Copy added files into the project by default (ADR-001).
- Link large or existing files in place when the user chooses.
- Detect scientific file types.
- Extract available metadata.
- Provide scientific file previews.
- Support tags, descriptions, and annotations.
- Connect related files and research records.
- Track file changes and checksums.
- Provide advanced scientific search.

### 5.2 Research Project Management

- Create and organize projects and subprojects.
- Define objectives, tasks, milestones, and deadlines.
- Support customizable project workflows.
- Display progress through boards, timelines, and milestones.
- Record completed, failed, interrupted, and abandoned work.
- Connect project activities to scientific files and results.

### 5.3 Scientific Knowledge Management

- Scientific notes and documentation.
- Formula and equation library.
- Chemical reaction and mechanism records.
- Literature and reference management.
- Links between papers, experiments, calculations, and results.
- Protocols, SOPs, and scientific resources.

### 5.4 Experimental and Computational Research

- Experimental records and sample information.
- Computational calculation records.
- Scientific input and output management.
- Scientific metadata extraction.
- Result visualization and analysis.
- Reproducibility and provenance tracking.

### 5.5 Laboratory Management

Future capabilities:

- Chemical inventory.
- Equipment management.
- Chemical and equipment availability.
- Laboratory maintenance history.
- Resource consumption and budgeting.
- Laboratory losses and incident records.

### 5.6 Research Output Management

Future capabilities:

- Research articles and Supporting Information.
- Theses, books, reports, and presentations.
- Publication-ready data packages.
- Structured research exports.
- Reusable publication templates.

### 5.7 Research Toolbox

Future and incremental utilities:

- Scientific calculators.
- Unit conversion.
- Stoichiometry and molecular weight tools.
- Text cleaning and formatting.
- Scientific translation preparation.
- DOI lookup and citation formatting.
- PDF and image utilities.

### 5.8 Scientific AI

Optional future module:

- Scientific file interpretation.
- Automated descriptions and summaries.
- Semantic search.
- Error and anomaly detection.
- Suggested file relationships.
- Research assistance.

AI-generated information must be identifiable as generated content and must retain references to supporting source data whenever possible.

---

## 6. MVP Scope

### 6.1 MVP Objective

Deliver a reliable desktop application that allows individual researchers to create research projects, connect existing scientific files, organize metadata and notes, establish relationships, and use basic scientific previews.

The MVP must establish a foundation that can be expanded without replacing the core architecture.

### 6.2 MVP Features

**A. Project Management**

- Create, edit, and archive projects.
- Define project metadata.
- Create basic tasks and milestones.
- Connect files and notes to projects.
- Provide a basic project overview.

**B. Scientific File Management**

- Add files to a project; copy them into the project by default.
- Suggest linking for large files; index existing folders.
- Never modify, move or delete the original files.
- Track original and managed file locations.
- Detect supported file formats.
- Calculate file checksums.
- Extract basic metadata.
- Allow manual correction of detected metadata.
- Provide basic file preview where supported.

**C. Initial Scientific Format Support**

The first implementation should prioritize:

| Format | MVP Support |
|---|---|
| XYZ | Structure parsing and basic preview |
| CIF | Structure parsing and basic preview |
| Quantum ESPRESSO Input/Output | Format recognition and metadata extraction |
| CSV | Tabular data preview |
| PDF | File indexing, attachment, and basic preview |

The initial implementation should focus on a reliable subset of features rather than attempting comprehensive parsing of every format.

Additional formats must be addable through plugins.

**D. Scientific Notes**

- Create and edit project notes.
- Support Markdown.
- Link notes to projects and files.
- Support tags and basic metadata.
- Preserve notes as ordinary files.

**E. Scientific Relationships**

- Connect projects, files, notes, and research records.
- Record relationships between input files, output files, structures, and results.
- Display basic relationship information.
- Preserve provenance where available.

**F. Basic Scientific Visualization**

- Display supported molecular structures.
- Preview tabular scientific data.
- Display basic plots where appropriate.
- Avoid blocking the user interface during processing.

**G. Foundational Template Engine**

- Provide basic project templates.
- Allow project creation from a template.
- Support configurable folder structures.
- Support predefined project metadata.
- Support basic task and milestone templates.
- Allow users to customize templates.

The MVP must establish the template data model and loading mechanism. A public template marketplace is not included.

### 6.3 Explicitly Excluded from MVP

- Full multi-user synchronization.
- Comprehensive Electronic Lab Notebook replacement.
- Complete chemical inventory management.
- Advanced laboratory financial management.
- Full AI research assistant.
- Public plugin marketplace.
- Public template marketplace.
- Full computational workflow execution.
- Advanced instrument integration.
- Support for every proprietary scientific format.
- Advanced publication submission workflows.
- Enterprise-level permission administration.

These capabilities may be introduced in later releases.

---

## 7. Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-001 | Users can create and manage research projects. | MVP |
| FR-002 | Users can link files and existing folders without moving them. | MVP |
| FR-003 | Added files are copied into the project by default; the user can choose to link. | MVP |
| FR-004 | Original and managed file locations are tracked separately. | MVP |
| FR-005 | The system calculates checksums for indexed files. | MVP |
| FR-006 | The system recognizes the initial supported scientific formats. | MVP |
| FR-007 | The system extracts available basic metadata. | MVP |
| FR-008 | Users can edit extracted metadata. | MVP |
| FR-009 | Users can create and manage Markdown notes. | MVP |
| FR-010 | Notes can be linked to projects and files. | MVP |
| FR-011 | Users can create basic tasks and milestones. | MVP |
| FR-012 | Users can connect related research files and records. | MVP |
| FR-013 | The system provides basic previews for supported formats. | MVP |
| FR-014 | The system provides basic molecular structure visualization. | MVP |
| FR-015 | Users can create projects from templates. | MVP |
| FR-016 | Users can customize and save templates. | MVP |
| FR-017 | The system supports plugin registration and discovery. | Foundation |
| FR-018 | Plugins can declare supported formats and capabilities. | Foundation |
| FR-019 | The system supports local search. | MVP |
| FR-020 | The application works without mandatory internet access. | MVP |
| FR-021 | The system preserves file provenance and relationships. | MVP |
| FR-022 | Users can export or access project notes as ordinary files. | MVP |
| FR-023 | The application supports future team roles and permissions. | Foundation |
| FR-024 | The system provides backup and recovery mechanisms. | Initial implementation |
| FR-025 | AI functionality can be added without making it mandatory. | Architecture |
| FR-026 | Users can compare calculations and see differing settings. | MVP |
| FR-027 | The system reports duplicate files without merging or deleting them. | MVP |
| FR-028 | Users can analyze pseudo-first-order kinetics from CSV data. | MVP |
| FR-029 | A photocatalysis template is provided. | MVP |

---

## 8. File Management and Storage Policy

### 8.1 Managed Copies (Default)

Adding a file copies it into the project folder (ADR-001).

Rules:

- The original file remains untouched.
- The managed copy receives its own storage reference.
- The system records the relationship between original and managed copy.
- Checksums are used to detect changes and possible duplicates.
- The system must not silently overwrite an existing managed copy.
- Synchronization between copies is not automatic in the MVP.

### 8.2 Linked Files

The application suggests linking for large files; the user decides. The size threshold is configurable.

Linked files stay in their original locations. A project with linked files is not fully portable, and the user must be told.

### 8.3 File Identity

File names and paths must not be treated as permanent identifiers.

The data model should use internal file identifiers and checksums, while recording paths and file metadata separately.

### 8.4 Storage Flexibility

The architecture must not assume that all project data will always be stored in one physical location.

Future storage backends and synchronization mechanisms should be possible without changing the scientific domain model.

---

## 9. Notes and Document Storage

Markdown is the default format for note content.

SQLite stores structured metadata such as:

- Note ID
- Title
- Project relationship
- Related file IDs
- Tags
- Creation and modification dates
- Note location

The Markdown file stores the actual note content.

This separation keeps the content portable and allows alternative editors, export formats, and storage implementations in the future.

The data model must not depend on Markdown-specific syntax for core relationships.

---

## 10. Template Engine Requirements

The Template Engine is a foundational core service.

A template may define:

- Project type
- Folder structure
- Project metadata fields
- Modules to activate
- Tasks and milestones
- Workflow stages
- Required plugins
- Input and output requirements
- Report structures

Template definitions should use versioned, documented, machine-readable formats such as JSON or YAML.

Template categories:

1. Official Templates
2. Community Templates
3. Personal Templates

Templates must be editable and reusable.

The architecture should support future sharing and distribution, but a marketplace is outside MVP scope.

---

## 11. Non-Functional Requirements

### 11.1 Performance

- The user interface must remain responsive during indexing and parsing.
- Long-running operations must execute asynchronously.
- Large scientific files must not unnecessarily load entirely into memory.
- Background operations should expose their progress and status.

### 11.2 Reliability

- File indexing must not modify original files.
- Interrupted operations must be recoverable where practical.
- Database migrations must preserve user data.
- File operations must handle missing or inaccessible paths safely.

### 11.3 Security and Privacy

- Core functionality must not require cloud accounts.
- External services must not receive research data without user consent.
- Plugins must have clearly defined permissions and capabilities.
- Sensitive project information must not be exposed through logs or telemetry by default.

### 11.4 Portability

- Linux
- Windows
- macOS

Project data should remain portable between supported operating systems wherever possible.

### 11.5 Maintainability

- Modular and documented code.
- Versioned APIs and data schemas.
- Automated tests.
- Database migration support.
- Plugin compatibility management.
- Clear separation between core and domain-specific functionality.

---

## 12. Core User Workflows

### Workflow A: Create a Research Project

1. User creates a project.
2. User selects a template or starts from an empty project.
3. The application creates project metadata and the selected folder structure.
4. User configures project details.
5. User starts adding research files and notes.

### Workflow B: Connect Existing Research Data

1. User selects an existing directory.
2. The application indexes its contents.
3. Supported file types are identified.
4. Metadata is extracted where possible.
5. The user reviews and corrects classifications.
6. The files are copied into the project by default.
7. The user may choose to link large files instead.

### Workflow C: Inspect a Computational Calculation

1. User adds a Quantum ESPRESSO calculation directory.
2. The application identifies supported input and output files.
3. The parser extracts available metadata.
4. The application presents the relevant calculation information.
5. The user connects the calculation to structures, notes, and related research records.

### Workflow D: Record Research Progress

1. User creates or updates a task or milestone.
2. User adds notes and observations.
3. User links related files and results.
4. Project progress is updated based on milestone states.
5. Failed or abandoned approaches remain part of the research history.

---

## 13. Data Model — Initial Concept

The entities, fields and integrity rules are defined in the ERD & Data Model document. It is the single source for the data model.

The main concepts are projects, files with content versions and locations, categories, records, notes, milestones and tasks, relationships, parser results and the activity log.

Scientific-specific data is added by plugins through namespaced metadata, not through core tables.

---

## 14. Success Metrics

Initial MVP success should be evaluated through:

- Successful project creation and reopening.
- Reliable indexing of supported files.
- Correct preservation of original files.
- Reliable managed-copy operations.
- Useful metadata extraction for initial formats.
- Usable note and file relationships.
- Responsive behavior during background processing.
- Successful project portability and backup recovery.
- Ability to add a new file-format plugin without modifying unrelated core functionality.

Quantitative performance targets will be defined during technical design and testing.

---

## 15. Risks and Mitigation

| Risk | Mitigation |
|---|---|
| Excessive MVP scope | Prioritize the core research workspace. |
| Complex scientific formats | Implement parsers incrementally through plugins. |
| File duplication and inconsistency | Track locations, checksums, and copy relationships. |
| Platform differences | Validate file operations on all target operating systems. |
| Plugin compatibility problems | Version plugin interfaces and declare dependencies. |
| Data loss | Implement safe operations, backup, and recovery. |
| Architecture overengineering | Build only the foundations required by near-term use cases. |
| Dependency on external AI services | Keep AI optional and separate from core functionality. |

---

## 16. Release Strategy

### Phase 1 — Product Foundation

- Finalize product requirements.
- Define technical architecture.
- Define initial data model.
- Define plugin and template specifications.
- Establish development and testing standards.

### Phase 2 — MVP

- Desktop application foundation.
- Project management.
- File indexing and managed copies.
- Metadata extraction.
- Markdown notes.
- File relationships.
- Basic scientific previews.
- Foundational Template Engine.

### Phase 3 — Chemistry Capabilities

- Improve ORCA and Gaussian parsers.
- Expand structure and spectroscopy support.
- Add experimental chemistry records.
- Add scientific analysis and visualization.

### Phase 4 — Research Ecosystem

- Advanced knowledge management.
- Laboratory management.
- Publication and reporting tools.
- Expanded templates and plugins.

### Phase 5 — Collaboration and Intelligence

- Multi-user collaboration.
- Advanced permissions.
- Optional AI services.
- Community plugin and template distribution.

---

## 17. Open Decisions for Technical Design

The following matters remain open and must be resolved through technical architecture, prototypes, or ADRs:

1. Final desktop and frontend technology selection.
2. Python backend integration and process communication.
3. Plugin API, compatibility, and isolation model.
4. Exact metadata schemas for initial scientific formats.
5. Molecular visualization library.
6. Managed storage layout and copy-conflict handling.
7. Backup and recovery implementation.
8. Database migration strategy.
9. Search implementation.
10. Template schema and version compatibility.

These are not reasons to delay the PRD. They are implementation and architecture decisions.

---

## 18. Definition of MVP Completion

The MVP is considered complete when:

- Users can create and manage research projects.
- Added files are copied into the project by default.
- Users can link files and existing folders without relocating them.
- Original and managed locations are distinguishable.
- Initial supported formats can be recognized and processed to the agreed level.
- Basic metadata can be extracted and edited.
- Users can create Markdown notes and connect them to research data.
- Basic relationships between projects, files, and notes are available.
- Basic scientific previews work for the supported formats.
- Projects can be created from customizable templates.
- Core functions work offline.
- Basic backup and recovery have been tested.
- Automated tests cover critical file and database operations.
- The application has been tested on the initial supported operating systems.

---

## 19. Product Direction Summary

Open Chemistry Research Platform is an open-source, local-first, cross-platform scientific workspace.

Its first release focuses on experimental and computational chemistry research management.

Its long-term architecture is based on a reusable, domain-independent core with extensible scientific plugins.

The product prioritizes data ownership, scientific traceability, interoperability, portability, and incremental development.

The MVP establishes the foundation; future releases expand scientific capabilities without compromising the independence and reusability of the core platform.

<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->

## Architecture Amendment: Scientific Data Ecosystem

**Status:** Approved Product Direction

### 1. Broad Scientific Data Compatibility

The platform must be designed to support a continuously
expandable ecosystem of scientific data formats, instruments,
analytical techniques, simulation tools, and computational
chemistry software.

The initial scope includes, but is not limited to:

- Spectroscopy: NMR, FTIR, Raman, UV-Vis.
- Analytical chemistry: GC-MS, LC-MS, HPLC.
- Characterization: XRD, XPS, TGA, DSC, SEM, TEM.
- Quantum chemistry: ORCA, Gaussian, Quantum ESPRESSO,
  VASP, CP2K, Q-Chem.
- Molecular simulation: GROMACS, LAMMPS, AMBER,
  CHARMM, DeepMD-kit.
- Molecular and crystallographic data: XYZ, CIF, PDB,
  MOL, SDF, MOL2.
- General scientific data: CSV, TSV, TXT, Excel, PDF,
  images, and other documented formats.

This list is illustrative, not exhaustive. The platform must
not depend on a fixed or closed list of supported formats.

### 2. Format-Independent File Management

Every file must be manageable even when its format is unknown
or no compatible parser is installed.

Minimum capabilities include:

- Registering and associating the file with projects.
- Recording its location, name, size, and checksum when possible.
- Adding notes, descriptions, and tags.
- Providing a generic preview when technically possible.
- Preserving the original file without modification.
- Supporting later re-analysis when a compatible plugin
  becomes available.

Unknown formats must not prevent file registration.

### 3. Scientific Format Ecosystem

Format recognition, scientific interpretation, metadata
extraction, validation, and specialized visualization must
be extensible through scientific plugins.

The Core Platform owns general file management and shared
data structures. Domain-specific plugins own format-specific
interpretation.

### 4. Unified Metadata and Provenance

Extracted metadata must preserve:

- Original file identity and content version.
- Source format and producer, when known.
- Plugin and parser version.
- Extraction timestamp and processing status.
- Units and scientific context where available.
- Links to the original source and related research entities.

Original data and extracted interpretations must remain
separate. Re-processing must not silently overwrite previous
results.

### 5. Incremental Compatibility Strategy

The supported-format registry is an evolving project artifact.
New formats may be proposed and added without redesigning
the Core Platform.

MVP support must prioritize a small, representative set of
formats. Comprehensive instrument and software coverage is
a long-term objective, not an MVP completion requirement.

### 6. Product Requirement

The platform must distinguish between:

1. File management support.
2. Format recognition support.
3. Scientific parsing and metadata extraction support.
4. Specialized preview and visualization support.

A file may be supported at one level without being supported
at all other levels.

<!-- END SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->
