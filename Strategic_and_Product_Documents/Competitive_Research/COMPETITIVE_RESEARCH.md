# Competitive Research
## Open Chemistry Research Platform

**Document type:** Product & Technical Competitive Analysis  
**Version:** 1.0  
**Status:** Research Draft – Initial Analysis  
**Date:** 2026-12-29

---

## 1. Purpose and Scope

The purpose of this document is to analyze existing software products and open-source projects that are relevant to the development of the Open Chemistry Research Platform.

The research focuses on two dimensions:

1. **Product and User Experience:** Features, workflows, target users, scientific capabilities, data organization, extensibility, and usability.
2. **Technical Architecture:** Application architecture, programming languages, databases, storage strategies, plugin systems, APIs, and scientific data processing.

The objective is not to reproduce existing products. It is to identify established solutions, understand their strengths and limitations, and define a differentiated product direction.

### 1.1 Product Context

The proposed product is:

> An open-source, local-first scientific workspace for experimental and computational chemistry, connecting research projects, scientific files, experiments, computational results, and research knowledge.

The initial target is individual chemistry researchers, with an architecture that can support teams and collaboration in later versions.

---

## 2. Competitive Landscape

Competitors and reference projects are divided into three categories.

| Category | Products | Relevance |
|---|---|---|
| Direct scientific competitors | Chemotion ELN, eLabFTW, PASTA-ELN | Scientific data and experiment management |
| Adjacent research platforms | NOMAD, AiiDA, ioChem-BD, openBIS, SciNote | Research data, computational workflows, laboratory management |
| Technical and UX references | Obsidian, DataLad, DVC | Local-first architecture, file management, versioning, extensibility |

These products do not all solve the same problem. Their features should therefore be evaluated in relation to their intended use cases.

---

## 3. Competitor Analysis

### 3.1 Chemotion ELN

**Category:** Direct competitor – Chemistry ELN  
**License:** AGPL-3.0  
**Repository:** https://github.com/ComPlat/chemotion_ELN  
**Documentation:** https://chemotion.net/docs/v2

**Product overview**

Chemotion is an electronic laboratory notebook specifically designed for chemists. It is part of the ComPlat research data infrastructure and is complemented by the Chemotion Repository and LabIMotion.

Its capabilities include:

- Electronic laboratory notebook.
- Chemical compound and experiment management.
- Research data organization.
- Chemical structure and spectroscopy-related functionality.
- Integration with a chemistry data repository.
- Customizable modules through LabIMotion.

**Technical architecture**

The development documentation describes the following stack:

- Backend: Ruby on Rails.
- Architecture: MVC with a JSON API.
- Database: PostgreSQL.
- Frontend: React.
- Deployment: Docker-based distribution.

Sources:
- https://chemotion.net/docs/development
- https://github.com/ComPlat/chemotion_ELN

**Strengths**

- Designed specifically for chemistry.
- Established chemistry-oriented data structures.
- Strong connection between experiments and chemical information.
- Integration with a research data repository.
- Open-source development and academic research infrastructure.

**Limitations and opportunities**

Chemotion is primarily an ELN-oriented platform. Our opportunity is not to duplicate its laboratory notebook, but to investigate whether a broader desktop research workspace can provide a more integrated experience across experimental research, computational chemistry, existing local files, project planning, and scientific knowledge.

**Lessons for our product**

- Chemistry-specific data models are essential.
- Experimental records should be connected to compounds and analytical results.
- Repository integration should be considered in the long-term architecture.
- Scientific modules should be customizable without changing the entire core.

---

### 3.2 eLabFTW

**Category:** Direct competitor – Open-source ELN  
**License:** AGPL  
**Repository:** https://github.com/elabftw/elabftw  
**Documentation:** https://doc.elabftw.net/

**Product overview**

eLabFTW is an open-source electronic laboratory notebook designed for research teams.

Its features include:

- Experiment and protocol management.
- Laboratory inventory.
- Equipment and resource management.
- Resource booking and scheduling.
- Search and categorization.
- Permissions and team management.
- REST API.
- LaTeX and molecule-editor support.
- Import and export functionality.

**Technical architecture**

The official installation documentation describes a containerized web application with:

- Application: Nginx and PHP-FPM.
- Database: MySQL.
- Persistent storage for uploaded files.
- Docker-based deployment.

It is designed primarily as a self-hosted server application accessed through a browser.

Sources:
- https://github.com/elabftw/elabftw
- https://doc.elabftw.net/docs/install/intro/

**Strengths**

- Mature open-source ELN.
- Broad laboratory-management functionality.
- Inventory and equipment management.
- Team permissions and collaboration.
- API and integration capabilities.
- Self-hosting and institutional deployment.

**Limitations and opportunities**

Its server-oriented architecture differs from our local-first desktop direction. Its general laboratory data model also leaves room for deeper integration of computational chemistry workflows and specialized scientific file analysis.

**Lessons for our product**

- Inventory and equipment management should be linked to experiments and projects.
- Permissions should be considered in the data model from the beginning.
- APIs are important for future integrations.
- Laboratory-management functionality should be modular rather than mandatory for every user.

---

### 3.3 PASTA-ELN

**Category:** Direct competitor – Local desktop ELN  
**Repository:** https://github.com/PASTA-ELN/pasta-eln

**Product overview**

PASTA-ELN is a local electronic laboratory notebook for experimental scientists. It organizes raw data, metadata, projects, and associated files in a desktop application.

**Technical architecture**

The public repository describes:

- Python.
- PySide6.
- Desktop application architecture.
- Separate dependency requirements for Linux and Windows.

Source:
- https://github.com/PASTA-ELN/pasta-eln

**Strengths**

- Desktop-first approach.
- Local data organization.
- Direct relevance to experimental research.
- Python-based implementation.
- Useful reference for offline scientific workflows.

**Limitations and opportunities**

PASTA-ELN is an important reference for local experimental research management, but our proposed scope is broader: computational chemistry, scientific provenance, advanced file relationships, extensible scientific plugins, project workflows, and knowledge management.

**Lessons for our product**

- Local-first scientific software is a valid product direction.
- Existing research folders should be treated as first-class data sources.
- Offline functionality should not be an afterthought.
- Desktop software must provide a smooth file-system integration experience.

---

### 3.4 NOMAD

**Category:** Adjacent competitor – Scientific Research Data Management  
**Repository:** https://github.com/FAIRmat-NFDI/nomad  
**Documentation:** https://docs.nomad-lab.eu/

**Product overview**

NOMAD is an open research data management platform originally focused on materials science and computational research data.

Its capabilities include:

- Scientific file parsing.
- Metadata extraction and normalization.
- Structured research data archives.
- Scientific search.
- Data sharing and publication.
- Extensible scientific schemas and parsers.

**Technical architecture**

The public documentation describes a service-oriented, containerized architecture.

Important components include:

- Python-based application and backend.
- Separate application and worker services.
- Background processing for parsing and normalization.
- Elasticsearch-based search infrastructure.
- Plugin-based extension mechanisms.

NOMAD supports parser plugins that identify files through filenames, MIME types, or file contents and map extracted information into structured archives.

Sources:
- https://docs.nomad-lab.eu/develop/explanation/architecture.html
- https://docs.nomad-lab.eu/howto/plugins/plugins.html
- https://docs.nomad-lab.eu/howto/plugins/types/parsers.html
- https://github.com/FAIRmat-NFDI/nomad

**Strengths**

- Strong scientific data-processing architecture.
- Parser and plugin ecosystem.
- Structured metadata extraction.
- Separation of processing from the user-facing application.
- Strong focus on FAIR research data.

**Limitations and opportunities**

NOMAD is a web-based research data management platform, not a lightweight local desktop workspace. Its infrastructure is more complex than what an individual researcher should need for basic local project management.

**Lessons for our product**

NOMAD is one of the most important technical references for our architecture.

We should adopt the following principles:

- File parsers should be independent modules.
- Parsing should run in background workers.
- Raw files should be preserved.
- Extracted metadata should follow a normalized schema.
- Scientific plugins should be independently installable.
- File detection should use content and format information, not only extensions.

We should not reproduce NOMAD's infrastructure complexity in the first version.

---

### 3.5 AiiDA

**Category:** Adjacent competitor – Computational Science Workflow Management  
**Repository:** https://github.com/aiidateam/aiida-core  
**Documentation:** https://aiida.readthedocs.io/

**Product overview**

AiiDA is an open-source infrastructure for managing, automating, and reproducing computational science workflows.

Its most important capabilities include:

- Computational workflow automation.
- Calculation and job management.
- Input and output tracking.
- Scientific data provenance.
- Workflow execution on remote computers and HPC systems.
- Advanced graph-based data queries.

**Technical architecture**

The public documentation and repository show:

- Python-based core.
- PostgreSQL-based persistent storage.
- SQLAlchemy ORM.
- Disk-objectstore for larger stored file content.
- Broker integrations, including RabbitMQ and ZeroMQ.
- Entry-point-based plugin architecture.

AiiDA records calculations and their relationships in provenance graphs.

Sources:
- https://aiida.readthedocs.io/projects/aiida-core/en/stable/intro/index.html
- https://aiida.readthedocs.io/projects/aiida-core/en/stable/internals/plugin_system.html
- https://aiida.readthedocs.io/projects/aiida-core/en/stable/internals/storage/psql_dos.html
- https://github.com/aiidateam/aiida-core

**Strengths**

- Strong scientific provenance model.
- Reproducible computational workflows.
- Extensive calculation history.
- Plugin-based integration with scientific codes.
- Support for remote computing and HPC environments.

**Limitations and opportunities**

AiiDA is specialized infrastructure for computational workflows. It is not intended to provide a complete research-management environment for both experimental and computational chemists.

**Lessons for our product**

AiiDA provides a valuable model for scientific relationships.

We should represent relationships such as:

- Structure → Calculation Input.
- Calculation Input → Calculation Output.
- Calculation Output → Optimized Structure.
- Experiment → Measurement.
- Measurement → Processed Result.
- Result → Figure.
- Figure → Publication.

The underlying model should support provenance and traceability without requiring the full complexity of a dedicated workflow engine in the MVP.

---

### 3.6 ioChem-BD

**Category:** Adjacent competitor – Computational Chemistry Data Platform  
**Documentation:** https://docs.iochem-bd.org/  
**Website:** https://www.iochem-bd.com/

**Product overview**

ioChem-BD is a platform for managing the lifecycle of computational chemistry and materials science digital files.

Its modules support:

- Data creation and curation.
- Scientific data conversion.
- Storage and indexing.
- Chemical-aware search.
- Data validation and enrichment.
- Visualization and post-processing.
- Data publication and sharing.

**Architecture**

The documentation describes a modular platform with three principal modules:

- Create.
- Browse.
- Find.

Its conversion infrastructure includes tools for transforming computational chemistry text outputs into structured representations such as Chemical Markup Language (CML).

Sources:
- https://docs.iochem-bd.org/doc/what-is-iochem-bd.html
- https://www.iochem-bd.com/tryproduct.html

**Strengths**

- Specialized computational chemistry data management.
- Chemical-aware search.
- Conversion of scientific outputs into structured data.
- Modular architecture.
- Support for data publishing and sharing.

**Limitations and opportunities**

Its scope is centered on computational chemistry data. Our product aims to connect computational results with experimental work, project planning, scientific notes, formulas, and research outputs in a local desktop environment.

**Lessons for our product**

- Scientific conversion and normalization deserve a dedicated subsystem.
- Chemical-aware search can become a major differentiating feature.
- Data publishing should be supported through exportable, structured research packages.

---

### 3.7 SciNote

**Category:** Adjacent competitor – Commercial ELN and Laboratory Management  
**Website:** https://www.scinote.net/

**Product overview**

SciNote is a commercial ELN platform offering:

- Experiment and protocol management.
- Project and task organization.
- Laboratory inventory.
- Team collaboration.
- Workflow visualization.
- Reporting.
- Compliance-oriented functionality.
- Templates and protocol management.

**Architecture and deployment**

SciNote is presented as a cloud-based platform. Its detailed internal technical architecture is not treated as verified in this research.

Sources:
- https://www.scinote.net/product/
- https://www.scinote.net/product/eln/

**Strengths**

- Integrated laboratory workflows.
- Structured templates.
- Project and task relationships.
- Reporting capabilities.
- Inventory and team integration.

**Lessons for our product**

- Templates should instantiate meaningful workflows, not merely create empty folders.
- Protocols, tasks, experiments, and resources should be connected.
- Reporting should be generated from structured project data.

---

### 3.8 Obsidian

**Category:** Technical and UX Reference – Local Knowledge Management  
**Website:** https://obsidian.md/  
**Developer documentation:** https://docs.obsidian.md/

**Product overview**

Obsidian is a local knowledge-management application based on Markdown files stored in folders.

**Technical and architectural principles**

- Notes are ordinary Markdown files.
- A vault is a folder and its subfolders.
- Plugins extend application functionality.
- Plugins can interact with the local vault through application APIs.

Sources:
- https://obsidian.md/help/import/markdown
- https://docs.obsidian.md/plugins/vault
- https://docs.obsidian.md/Plugins/Getting%20started/Build%20a%20plugin

**Strengths**

- Local-first data model.
- User control over files.
- Portable Markdown format.
- Extensibility through plugins.
- Strong knowledge-linking experience.

**Lessons for our product**

Obsidian provides an important UX and architecture reference.

We should consider:

- User-readable metadata files.
- Markdown-based notes and documentation.
- Internal links between scientific entities.
- Plugin-based functionality.
- Avoiding unnecessary proprietary data formats.

However, scientific data requires richer structured metadata than ordinary notes. Markdown alone is not sufficient as the primary data model.

---

### 3.9 DataLad and DVC

**Category:** Technical Reference – Scientific Data Versioning

**Repositories and documentation:**

- DataLad: https://github.com/datalad/datalad
- DataLad documentation: https://docs.datalad.org/
- DVC: https://dvc.org/
- DVC documentation: https://doc.dvc.org/

**Product overview**

DataLad and DVC address data versioning and reproducibility challenges.

DataLad combines Git with git-annex to manage datasets, file identities, content availability, and distributed data workflows.

DVC uses Git-compatible metadata to track data assets, experiments, and pipelines without placing large datasets directly in ordinary Git history.

Sources:
- https://docs.datalad.org/en/latest/basics.html
- https://handbook.datalad.org/en/latest/basics/101-180-FAQ.html
- https://doc.dvc.org/user-guide

**Strengths**

- Scientific data versioning.
- Content-based identification.
- Reproducibility.
- Large-file management.
- Integration with established developer workflows.

**Lessons for our product**

We should not use ordinary Git as the default storage mechanism for large scientific datasets.

Instead, the architecture should distinguish between:

- Application configuration and documentation.
- Structured metadata.
- Small text-based scientific files.
- Large raw experimental and computational data.
- Derived results and generated figures.

Git, Git LFS, git-annex, or DVC can be considered as optional integrations depending on the user's workflow.

---

### 3.10 openBIS

**Category:** Adjacent competitor – Research Data Management

**Website:** https://openbis.ch/

openBIS is relevant as a reference for institutional research data management, structured datasets, and laboratory information infrastructure.

It should be included in the broader competitor landscape, especially when investigating data models, metadata organization, and integrations with laboratory systems.

Its detailed technical stack and extension mechanisms require a separate source-level investigation before making implementation comparisons.

---

## 4. Comparative Summary

| Product | Primary focus | Local-first / Desktop | Scientific specialization | Extensibility |
|---|---|---|---|---|
| Chemotion ELN | Chemistry ELN | Primarily server-based | High – Chemistry | Custom modules and integrations |
| eLabFTW | General ELN | Self-hosted server | General laboratory research | API and integrations |
| PASTA-ELN | Experimental ELN | Desktop / local | Experimental research | Further investigation required |
| NOMAD | Scientific data management | Local deployment possible, service-oriented | Materials science | Parser and plugin ecosystem |
| AiiDA | Computational workflows | Local and remote execution | Computational science | Extensive plugin system |
| ioChem-BD | Computational chemistry data | Modular server platform | Computational chemistry | Modular services and converters |
| SciNote | ELN and lab management | Cloud-oriented | General laboratory research | Templates and integrations |
| Obsidian | Knowledge management | Local desktop | General knowledge | Community plugins |
| DataLad | Dataset management | Local-first | Scientific datasets | Python and CLI ecosystem |
| DVC | Data and pipeline versioning | Local and remote | Data science and reproducibility | Integrations and APIs |
| openBIS | Research data management | Deployment-dependent | Research data infrastructure | Requires deeper investigation |

**Important:** This table is a qualitative comparison of product positioning, not a benchmark. It does not imply that every feature has been tested hands-on.

---

## 5. Cross-Competitor Findings

### 5.1 Scientific File Management Is a Core Capability

NOMAD, ioChem-BD, and AiiDA demonstrate that scientific files should not be treated as ordinary attachments.

They contain structured information that can be extracted, normalized, indexed, and linked to other research objects.

**Product implication:** Scientific File Management should be a foundational module rather than a secondary feature.

### 5.2 Provenance and Relationships Matter

AiiDA demonstrates the value of recording relationships between inputs, calculations, outputs, and derived results.

A scientific result should be traceable to its original inputs and processing history.

**Product implication:** The data model must support provenance and relationships from the beginning.

### 5.3 Local-First Does Not Mean Unstructured

PASTA-ELN and Obsidian demonstrate different aspects of local software and file ownership.

However, a chemistry research platform needs both:

- Direct access to user-controlled files.
- Structured metadata and relationships.

**Product implication:** Use the filesystem for scientific assets and a structured database for application metadata.

### 5.4 Plugin Architecture Is a Strong Strategic Choice

NOMAD and AiiDA demonstrate how scientific capabilities can be extended independently.

**Product implication:** Scientific format parsers, visualization tools, and domain-specific workflows should be implemented as plugins with defined interfaces.

### 5.5 Templates Should Represent Workflows

SciNote and other structured research platforms show the value of reusable protocols and workflows.

**Product implication:** Our Template Engine should create projects with configurable stages, tasks, metadata fields, dependencies, and expected outputs—not just folders.

### 5.6 Large Scientific Files Need a Separate Strategy

DVC and DataLad demonstrate that large data assets should not be handled like ordinary source-code files.

**Product implication:** The application should preserve original data and use content checksums and stable identifiers. Advanced versioning should be optional and integration-based.

---

## 6. Identified Product Opportunities

The following opportunities are hypotheses derived from the comparison. They must be validated with actual chemistry researchers.

| Opportunity | Importance | Priority |
|---|---|---|
| Unified experimental and computational research workspace | Very high | Core direction |
| Local-first scientific file management | Very high | MVP |
| Automatic scientific file detection and metadata extraction | Very high | MVP |
| Relationships and scientific provenance | Very high | MVP foundation |
| Configurable project templates | High | MVP foundation |
| Scientific preview and visualization | High | MVP |
| Scientific knowledge and formula management | High | Early development |
| Optional AI-based scientific assistance | Medium-high | Later |
| Laboratory inventory and equipment management | Medium | Later |
| Advanced team collaboration | Medium | Later |
| Template and plugin community repository | Medium | Long-term |
| Advanced scientific data versioning | Medium | Integration-based |

---

## 7. Recommended Product Positioning

### 7.1 Proposed Positioning Statement

> An open-source, local-first scientific workspace that connects research projects, scientific files, experimental workflows, computational results, and research knowledge in one extensible desktop environment.

### 7.2 Differentiation Strategy

The product should not attempt to become a direct replacement for every existing ELN, workflow manager, or research repository.

Instead, it should focus on the integration layer between these research activities.

Its key differentiators should be:

1. Local-first desktop experience.
2. Unified support for experimental and computational chemistry.
3. Scientific file intelligence and metadata extraction.
4. Relationships and provenance across research assets.
5. Modular scientific plugins.
6. Configurable project and workflow templates.
7. User-controlled files and portable metadata.
8. Optional AI functionality without making AI a core dependency.

---

## 8. Technical Recommendations

The competitor analysis supports the following preliminary architecture decisions.

| Area | Recommendation | Reference |
|---|---|---|
| Desktop application | Tauri 2 | Product requirement |
| Frontend | React + TypeScript | Product requirement |
| Scientific backend | Python service/process | NOMAD, AiiDA |
| Initial database | SQLite | Local-first requirement |
| File storage | Original filesystem locations | Obsidian, DataLad |
| Metadata | Structured JSON/YAML + database | NOMAD, AiiDA |
| Search | SQLite FTS initially | Local-first requirement |
| Scientific parsers | Independent plugin interfaces | NOMAD |
| Workflow relationships | Relational model with graph-ready structure | AiiDA |
| Background processing | Worker/job system | NOMAD |
| Large-file versioning | Optional DataLad/DVC/Git LFS integration | DataLad, DVC |
| Templates | Versioned JSON/YAML definitions | Product requirement |

These are architectural recommendations, not final implementation decisions. They should be validated through ADRs and small technical prototypes.

### 8.1 Important Architecture Principles

- Preserve original scientific files.
- Never silently move or modify user files.
- Use stable internal IDs rather than relying only on filenames or paths.
- Use checksums to identify file content.
- Keep file parsing separate from the UI.
- Run expensive processing in the background.
- Make plugins independently testable.
- Keep the core usable without AI or external services.
- Support database migrations and metadata schema evolution.
- Design for future collaboration without making a server mandatory in the MVP.

---

## 9. MVP Implications

The competitor analysis supports the following MVP scope.

### Include in MVP

1. Project and subproject management.
2. Scientific file and folder indexing.
3. File type detection.
4. Basic metadata extraction.
5. Scientific notes and descriptions.
6. Relationships between projects, files, and results.
7. Foundational Template Engine.
8. Basic scientific preview and visualization.

### Exclude from Initial MVP

- Full laboratory inventory.
- Comprehensive financial management.
- Advanced multi-user collaboration.
- Full AI research assistant.
- Full scientific workflow execution engine.
- Template marketplace.
- Complete support for every proprietary scientific format.
- Full replacement for specialized ELN systems.

---

## 10. Research Limitations and Next Steps

This document is an initial competitive analysis based on publicly available product pages, documentation, and repositories.

It is not a complete hands-on evaluation of every competitor.

The following areas require further investigation:

1. openBIS internal architecture, database, and extension mechanisms.
2. Detailed PASTA-ELN data model and plugin capabilities.
3. Chemotion's current data model and module extension mechanisms.
4. Real-world usability testing of selected ELNs.
5. Scientific format coverage across ORCA, Gaussian, CIF, XYZ, NMR, IR, and other relevant formats.
6. Template import/export and customization capabilities.
7. Offline behavior, backup, synchronization, and recovery.
8. License compatibility and dependencies for potential code or library reuse.

### Recommended Next Research Activities

- Perform a feature-by-feature evaluation of the seven most relevant products.
- Inspect selected GitHub repositories and their dependency manifests.
- Review database models and extension interfaces.
- Test representative workflows using sample chemistry datasets.
- Interview experimental and computational chemistry researchers.
- Convert validated findings into PRD requirements and architecture decisions.

---

## 11. Primary Sources

The following official sources were used as the basis for this document.

### Scientific Research Platforms

- Chemotion ELN – https://github.com/ComPlat/chemotion_ELN
- Chemotion Development Documentation – https://chemotion.net/docs/development
- eLabFTW – https://github.com/elabftw/elabftw
- eLabFTW Installation Documentation – https://doc.elabftw.net/docs/install/intro/
- PASTA-ELN – https://github.com/PASTA-ELN/pasta-eln
- NOMAD – https://github.com/FAIRmat-NFDI/nomad
- NOMAD Architecture – https://docs.nomad-lab.eu/develop/explanation/architecture.html
- NOMAD Plugin Documentation – https://docs.nomad-lab.eu/howto/plugins/plugins.html
- AiiDA – https://github.com/aiidateam/aiida-core
- AiiDA Documentation – https://aiida.readthedocs.io/
- ioChem-BD – https://docs.iochem-bd.org/
- SciNote – https://www.scinote.net/
- openBIS – https://openbis.ch/

### Technical and UX References

- Obsidian – https://obsidian.md/
- Obsidian Developer Documentation – https://docs.obsidian.md/
- DataLad – https://github.com/datalad/datalad
- DataLad Documentation – https://docs.datalad.org/
- DVC – https://dvc.org/
- DVC Documentation – https://doc.dvc.org/user-guide

---

**Document Status:** Research Draft – Initial Analysis  
**Next Review:** After detailed competitor validation and user research  
**Related Documents:** Vision & Scope, PRD, Technical Architecture, Plugin Specification, Template Specification
