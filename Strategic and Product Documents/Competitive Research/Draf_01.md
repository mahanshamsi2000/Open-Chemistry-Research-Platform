# Competitive Research
## Open Chemistry Research Platform

**Document Version:** 0.1  
**Status:** Initial Research Draft  
**Date:** 2026-12-29

---

## 1. Research Objective

The purpose of this research is to evaluate existing scientific software, identify relevant competitors and alternative solutions, understand their strengths and limitations, and discover opportunities for the Open Chemistry Research Platform.

The research focuses on:

- Scientific data and file management
- Experimental and computational chemistry workflows
- Research project and knowledge management
- Scientific provenance and reproducibility
- Plugin and template ecosystems
- Local-first and open-source software

The objective is not to replicate existing products, but to identify what should be adopted, improved, integrated, or deliberately excluded.

## 2. Competitive Landscape

Competitors and reference products are divided into five categories.

| Category | Products |
|---|---|
| Electronic Lab Notebooks | Chemotion ELN, eLabFTW, openBIS, SciNote, Benchling, LabArchives |
| Computational Research | AiiDA, ioChem-BD, NOMAD, QCArchive |
| Scientific Data & Reproducibility | Materials Cloud, DVC, DataLad, Git |
| Project & Knowledge Management | Obsidian, Notion, OpenProject |
| Research Repositories | Zenodo, Chemotion Repository |

These products are not all direct competitors. Some are complementary tools or technical references.

## 3. Competitor Comparison

| Product | Main Focus | Relevant Capabilities | Main Lessons |
|---|---|---|---|
| Chemotion ELN | Experimental chemistry | Molecules, reactions, samples, analytical data, customizable elements | Chemistry-specific data models |
| eLabFTW | Open-source ELN | Experiments, protocols, resources, inventory, collaboration | Simple and accessible laboratory workflows |
| openBIS | Scientific data management | ELN, inventory, FAIR data, APIs, plugins, audit trail | Connecting experiments, samples and datasets |
| SciNote | Laboratory management | Templates, workflows, tasks, inventory, reporting | Reusable experimental workflows |
| Benchling | R&D platform | Unified data, configurable workflows, permissions, integrations | Connected scientific data and configurable processes |
| LabArchives | Electronic lab notebook | Scientific notes, attachments, chemical sketches, integrations | Flexible recording and presentation of research data |
| AiiDA | Computational science | Workflow automation, provenance graphs, plugin ecosystem | Reliable computational provenance |
| ioChem-BD | Computational chemistry | Calculation management, output analysis, data publication | Domain-specific computational chemistry management |
| NOMAD | Materials science data | Automatic parsing, structured archives, schemas, workflows | Extensible parsers and standardized scientific metadata |
| QCArchive | Quantum chemistry | Large-scale calculation storage, execution and retrieval | Scalable computational data management |
| Materials Cloud | Computational materials science | Data sharing, workflows, provenance and archiving | Publishing complete computational workflows |
| DVC | Data versioning | Data tracking, pipelines, experiment management | Separating large data from Git-managed metadata |
| DataLad | Distributed data management | Large datasets, versioning, provenance, nested datasets | Local and distributed data management |
| Git | Version control | History, branching, collaboration and recovery | Mature version-control concepts |
| Obsidian | Local knowledge management | Local Markdown files, links, community plugins | User ownership and local-first knowledge |
| Notion | Workspace and templates | Databases, project templates, marketplace | Composable templates and community sharing |
| OpenProject | Project management | Tasks, Gantt, agile workflows, collaboration | Mature project planning capabilities |
| Zenodo | Research repository | Data and software publication, DOI, communities, APIs | Integration with scientific publication workflows |

## 4. Important Findings

### 4.1 Experimental Research

Chemotion ELN, eLabFTW and openBIS demonstrate that laboratory documentation is more valuable when experiments are connected to samples, materials, protocols and results.

The product should therefore avoid treating experimental records as isolated notes or attachments.

**Opportunity:** A unified research model connecting experiments, samples, chemicals, files, observations and results.

### 4.2 Computational Chemistry

AiiDA, ioChem-BD, NOMAD and QCArchive demonstrate the importance of specialized computational data management.

Important concepts include:

- Structured metadata extraction
- Calculation inputs and outputs
- Computational methods and parameters
- Calculation status and errors
- Data provenance
- Relationships between calculations and results

**Opportunity:** A unified interface for managing computational files from different chemistry software packages, without attempting to replace specialized workflow engines such as AiiDA.

### 4.3 Scientific Data Management

DVC, DataLad and Git provide mature concepts for data tracking, history and reproducibility.

The application should not attempt to reinvent all version-control functionality.

**Opportunity:** Provide a scientific interface on top of suitable existing technologies, with file identity, checksums, metadata, history and provenance.

### 4.4 Project and Knowledge Management

Obsidian demonstrates the value of local files and interconnected knowledge.

Notion demonstrates the value of reusable, composable templates and community sharing.

OpenProject demonstrates mature project planning and task-management concepts.

**Opportunity:** Combine research-specific knowledge and project management with scientific file relationships rather than building another generic project-management application.

### 4.5 Scientific Publishing and Repositories

Zenodo and Materials Cloud show that research data should be prepared for sharing and reuse throughout the research lifecycle.

**Opportunity:** Generate structured research packages that can later be exported to established repositories instead of building a competing repository in the early stages.

## 5. Template Ecosystem Analysis

Template functionality already exists in general-purpose and scientific products.

Examples:

- Notion provides a large template marketplace with reusable project plans, databases and workflows.
- SciNote supports reusable task and workflow templates.
- Benchling provides configurable scientific workflows and templates.
- Chemotion supports customization through generic elements and segments.

The opportunity is not simply to offer templates. It is to make templates scientifically meaningful.

### Proposed Differentiation

A chemistry research template should be capable of defining:

- Project type and metadata
- Folder structure
- Scientific modules and plugins
- Experimental or computational stages
- Tasks and milestones
- Forms and required scientific fields
- Workflow dependencies
- Expected input and output files
- Reports and deliverables

### Marketplace Direction

The proposed Template Marketplace should support:

- Official templates
- Community templates
- Personal templates
- Search and discovery
- Versioning and compatibility
- Installation and updates
- Publishing and community feedback
- Dependency declarations
- Validation and security controls

Templates should preferably be declarative data packages rather than arbitrary executable code.

Plugin installation and template installation must be treated as separate security operations.

## 6. Preliminary Gap Analysis

The following opportunities are hypotheses derived from the initial product comparison. They must be validated through user research and deeper competitor testing.

| Potential Opportunity | Importance | Initial Priority |
|---|---|---|
| Scientific file management across multiple chemistry domains | Very High | MVP |
| Automatic metadata extraction | Very High | MVP |
| Links between files, experiments and calculations | Very High | MVP |
| Scientific provenance visualization | High | MVP / Next |
| Experimental and computational templates | High | MVP foundation |
| Local-first desktop experience | High | MVP |
| Extensible scientific parser plugins | Very High | MVP foundation |
| Template Marketplace | High | Later release |
| Scientific knowledge management | High | Next releases |
| Laboratory inventory and equipment management | Medium | Later release |
| Integrated AI assistant | Medium | Later release |
| Research publication package generation | High | Later release |

## 7. Preliminary Product Positioning

Proposed positioning:

**An open-source, local-first scientific workspace that connects research projects, scientific files, experiments, computational results and research knowledge in one extensible environment.**

Potential differentiation:

1. Chemistry-focused rather than general-purpose project management.
2. Experimental and computational research support within one environment.
3. Local-first file management with no forced migration of existing research files.
4. Scientific metadata extraction and file relationships.
5. Extensible parser and plugin architecture.
6. Scientific project templates and a community-driven Template Marketplace.
7. Optional AI without mandatory cloud dependence.

These are proposed differentiators, not yet validated competitive advantages.

## 8. Strategic Recommendations

### Must Have

- Scientific file and folder management
- Chemistry-oriented metadata model
- Experimental and computational project support
- File relationships and provenance
- Extensible parser architecture
- Local-first operation
- Foundational Template Engine

### Should Have

- Scientific preview and visualization
- Advanced scientific search
- Research notes and formula management
- Reusable workflow templates
- Basic project planning
- Data export and reporting

### Future Opportunities

- Full Template Marketplace
- Community plugin ecosystem
- Advanced AI
- Laboratory inventory and equipment management
- Team collaboration and contribution management
- Repository integrations and publication packages

## 9. Research Limitations and Next Steps

This is an initial desk-research document based mainly on official product websites and documentation.

It does not yet establish:

- Complete feature parity between products
- Reliable comparative usability scores
- Verified user satisfaction across all products
- Detailed licensing and pricing comparisons
- Performance benchmarks
- A validated market gap
- Whether users would adopt the proposed combined platform

The next research phase should include:

1. Detailed analysis of 5–7 closest competitors.
2. Testing available demos and installation packages.
3. Reviewing selected open-source repositories and technical architecture.
4. Collecting user feedback from researchers and scientific communities.
5. Interviewing potential users in experimental and computational chemistry.
6. Revising the MVP and product positioning based on evidence.

## 10. Key References

- [Chemotion Documentation](https://chemotion.net/docs)
- [eLabFTW](https://www.elabftw.net/)
- [openBIS](https://openbis.ch/)
- [SciNote](https://www.scinote.net/)
- [Benchling](https://www.benchling.com/)
- [LabArchives](https://www.labarchives.com/)
- [AiiDA Documentation](https://aiida.readthedocs.io/)
- [ioChem-BD](https://www.iochem-bd.com/)
- [NOMAD](https://nomad-lab.eu/)
- [QCArchive](https://qcarchive.molssi.org/)
- [Materials Cloud](https://www.materialscloud.org/)
- [DVC Documentation](https://doc.dvc.org/)
- [DataLad](https://www.datalad.org/)
- [Git Documentation](https://git-scm.com/doc)
- [Obsidian](https://obsidian.md/)
- [Notion Marketplace](https://www.notion.com/templates)
- [OpenProject](https://www.openproject.org/)
- [Zenodo](https://zenodo.org/)

---

**Document Status:** Initial findings recorded. Product positioning and feature priorities remain subject to validation.
