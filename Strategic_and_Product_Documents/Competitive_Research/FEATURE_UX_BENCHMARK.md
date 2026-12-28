# Feature & UX Benchmark
## Open Chemistry Research Platform

**Document type:** Product Benchmark and UX Analysis  
**Version:** 1.0  
**Status:** Research Draft  
**Date:** 2026-12-29  
**Related document:** COMPETITIVE_RESEARCH.md

---

## 1. Purpose

This document evaluates the product capabilities and user workflows of seven relevant scientific and knowledge-management platforms.

The objective is to identify:

- How researchers interact with each product.
- How scientific projects and data are organized.
- How experiments and calculations are represented.
- How files, metadata, and scientific relationships are managed.
- Which UX patterns should be adopted, adapted, or avoided.
- Which product requirements should be included in our PRD.

This is a documentation-based benchmark, not a complete hands-on usability test. Statements about documented functionality are distinguished from hypotheses that require practical validation.

---

## 2. Benchmark Methodology

Each product is evaluated using six dimensions.

| Dimension | Evaluation criteria |
|---|---|
| Project organization | Projects, subprojects, folders, collections |
| Scientific data | Experiments, samples, calculations, measurements |
| File management | Import, indexing, metadata, preview, export |
| Scientific relationships | Links, provenance, dependencies |
| Workflow and templates | Reusable procedures, stages, automation |
| User experience | Navigation, discoverability, interaction complexity |

The following labels are used:

- **Strong:** A documented core capability.
- **Partial:** Supported, but limited or not the main focus.
- **External:** Requires another tool, integration, or additional infrastructure.
- **Not established:** Insufficient evidence to assess.

These labels are qualitative and should not be interpreted as measured performance scores.

---

# 3. Product-Level UX Analysis

## 3.1 Chemotion ELN

**Primary users:** Experimental chemists  
**Main focus:** Chemical samples, reactions, and experimental records.

Documentation: https://chemotion.net/docs/eln

### A. Typical user workflow

1. Open the ELN workspace.
2. Select or create a collection.
3. Create a sample or reaction.
4. Define chemical structures and sample properties.
5. Associate starting materials, reagents, and products with a reaction.
6. Record experimental information and analytical data.
7. Review, organize, and export research records.

### B. Main UX concepts

Chemotion uses domain-specific entities:

- Collections.
- Samples.
- Reactions.
- Wellplates.
- Screens.
- Research Plans.

The interface combines several areas:

- Action bar.
- Collection navigation.
- Element panel.
- Detail window.
- Detail tabs.

A sample represents a physical quantity of a chemical compound, not merely a molecular structure.

This distinction is important because multiple physical samples can share the same molecular structure while having different quantities, purities, identifiers, and histories.

Chemotion also supports operations such as splitting a sample into new samples while retaining a traceable relationship to the original.

### C. Strengths

- Chemistry-specific user experience.
- Explicit representation of samples and reactions.
- Structured chemical information.
- Traceable sample operations.
- Integration of molecular structures with experimental records.

### D. UX considerations

The specialized data model is powerful but requires users to understand Chemotion's terminology and organizational concepts.

Its documentation explicitly recommends studying the manual before beginning because all functionality may not be self-explanatory.

This suggests that domain-specific power must be balanced with onboarding and contextual guidance.

### E. Lessons for our product

1. Scientific entities should be modeled explicitly.
2. A physical sample must be distinguishable from its molecular structure.
3. Reactions should link reactants, reagents, products, and related experiments.
4. Sample transformations should preserve history.
5. The interface should explain scientific concepts without forcing new users to learn the entire data model immediately.

**Potential implementation:** A chemistry plugin should introduce entities such as Compound, Sample, Reaction, and Measurement without making them mandatory for computational or non-chemistry projects.

---

## 3.2 eLabFTW

**Primary users:** Laboratory researchers and research teams  
**Main focus:** Electronic laboratory notebooks and laboratory resources.

Documentation: https://doc.elabftw.net/

### A. Typical user workflow

1. Open the Experiments section.
2. Choose a scope or category.
3. Create an experiment.
4. Select an existing template or start with an empty record.
5. Add experimental information, steps, and custom fields.
6. Attach files and link other experiments or resources.
7. Review and share the record according to permissions.

### B. Main UX concepts

eLabFTW distinguishes between two major record types:

**Experiments**

Records of scientific investigations.

**Resources**

Objects available in the laboratory, such as:

- Chemicals.
- Equipment.
- Plasmids.
- Other laboratory materials.

Both can have categories, tags, statuses, templates, and links.

Experiment records can contain:

- Main text.
- Images and tables.
- Custom fields.
- Steps.
- Attachments.
- Permissions.
- Links to other records.

The documentation describes automatic saving for most fields, with a separate save action for the main text editor.

### C. Template workflow

Templates are reusable starting points for experiments and resources.

A template can contain:

- Instructions.
- Headings.
- Custom fields.
- Checklists.
- Tags.
- Links.
- Reusable attachments.

Structured fields can use suitable types, such as numeric values and units.

### D. Strengths

- Clear distinction between experiments and resources.
- Reusable templates.
- Structured experimental records.
- Laboratory inventory integration.
- Team permissions and scopes.
- Links between scientific records.

### E. UX considerations

The separate concepts of Experiment, Resource, Template, Category, and Scope create a structured environment.

However, users must understand which type of record they should create and how its visibility is controlled.

The template system is valuable because it encourages consistent data collection.

### F. Lessons for our product

1. Templates should define reusable scientific records.
2. Custom fields should support types and units.
3. Checklists should be associated with procedures.
4. Experiments and laboratory resources should be separate entities.
5. Autosave should be used carefully, with clear save-state feedback.
6. Visibility and ownership should be designed into the data model.

**Potential implementation:** A reusable form and workflow system that can be used by experimental, computational, and academic-writing templates.

---

## 3.3 PASTA-ELN

**Primary users:** Experimental scientists  
**Main focus:** Local research data, raw files, and associated metadata.

Documentation: https://pasta-eln.github.io/pasta-eln/

### A. Typical user workflow

1. Open the desktop application.
2. Select an existing project or create a new one.
3. Navigate through the project hierarchy.
4. Import files or drag files into a folder.
5. Scan files when necessary.
6. Select an item to inspect its details.
7. Edit metadata and organize research information.

### B. Main UX layout

The documented interface is organized into four areas:

- **Projects:** Select or create a project.
- **Home:** Browse the selected project's folder and item hierarchy.
- **Common Lists:** Access measurements, samples, workflows, devices, tags, and unidentified items.
- **Details:** View or edit the selected item.

The application also supports actions such as importing files, scanning files, and editing metadata.

### C. Local-first principles

PASTA-ELN emphasizes:

- Locally installed software.
- Local storage of research data and metadata.
- Flexible access to local hard drives.
- Explicit sharing of data.
- Add-ons for metadata extraction, plotting, reporting, and LLM integration.

### D. Strengths

- Desktop-oriented workflow.
- Direct interaction with project files.
- Clear project-centered navigation.
- Local data ownership.
- Separation between file browsing and item details.
- Add-on ecosystem.

### E. UX considerations

The project-centered interface is a useful model for researchers who work with many folders and files.

However, a project hierarchy alone is not sufficient for complex research relationships.

A file can belong to a folder while also being related to several experiments, calculations, publications, and scientific concepts.

### F. Lessons for our product

1. The selected project should provide the main working context.
2. File import should not be the only way to access research data.
3. Drag-and-drop and folder scanning are valuable interactions.
4. Common scientific lists should be accessible without navigating deeply through folders.
5. Details should appear in a predictable and reusable interface.
6. Local storage and explicit sharing should be foundational principles.

**Potential implementation:** A project workspace with a file browser, scientific entity lists, and a contextual details panel.

---

## 3.4 NOMAD

**Primary users:** Computational scientists and materials researchers  
**Main focus:** Scientific file parsing, normalized metadata, and research data publication.

Documentation: https://docs.nomad-lab.eu/

### A. Typical user workflow

1. Create a research project or upload area.
2. Upload individual files or compressed folders.
3. Let the platform identify recognized scientific formats.
4. Process recognized mainfiles using compatible parsers.
5. Generate structured entries.
6. Inspect extracted metadata and visualizations.
7. Search, analyze, share, or publish the data.

### B. Important file-processing behavior

NOMAD distinguishes between:

- Mainfiles recognized by a parser.
- Supporting files associated with a calculation.
- Files without an available parser.

A recognized mainfile can produce a structured entry.

If no parser is available, the file remains in the project and can still be downloaded, shared, or published.

Some common formats can also be previewed without scientific parsing.

### C. Strengths

- Structured scientific metadata.
- Parser-based file recognition.
- Background processing.
- Scientific schemas.
- Data search and visualization.
- Support for unrecognized files.
- API and batch-upload workflows.

### D. UX considerations

The distinction between original files and structured entries is especially important.

The user should be able to access the original file even when the application cannot understand its scientific format.

The platform's upload workflow also shows the importance of keeping related calculation files together so that parsers can associate them correctly.

### E. Lessons for our product

1. File recognition must be independent of file import.
2. A parser should never be required merely to preserve a file.
3. Original files and extracted metadata must remain separate.
4. Parsing failures should be visible and explainable.
5. Processing status should be accessible to the user.
6. A file may have several supporting files.
7. Parser results should be stored in a normalized representation.

**Potential implementation:** A File Processing Engine with parser registration, background jobs, processing status, error reporting, and normalized metadata.

---

## 3.5 AiiDA

**Primary users:** Computational scientists and research software developers  
**Main focus:** Reproducible computational workflows and scientific provenance.

Documentation: https://aiida.readthedocs.io/

### A. Typical user workflow

A typical AiiDA workflow involves:

1. Configure a computational environment and profile.
2. Register scientific codes and computational resources.
3. Define calculation inputs.
4. Execute a calculation or workflow.
5. Monitor process status.
6. Store input and output data.
7. Inspect provenance relationships.
8. Retrieve results and reuse them in later workflows.

### B. Main data concepts

AiiDA distinguishes between:

- Data nodes.
- Code nodes.
- Process nodes.
- Calculation processes.
- Workflow processes.

The relationships between these entities form a provenance graph.

This graph describes not only the result but also the data and processes that produced it.

### C. Strengths

- Reproducible scientific workflows.
- Explicit calculation history.
- Data provenance.
- Process status tracking.
- Relationships between inputs and outputs.
- Integration with computational resources.

### D. UX considerations

AiiDA is a technical workflow infrastructure rather than a conventional desktop research-management application.

Its workflows often require Python APIs or command-line interaction.

This is powerful for computational scientists but should not be the default interaction model for all researchers.

### E. Lessons for our product

1. Scientific provenance must be modeled from the beginning.
2. Calculation inputs and outputs must remain connected.
3. Process status should be represented explicitly.
4. Failed calculations should remain part of the research history.
5. Workflow execution and workflow documentation should be separate capabilities.
6. The interface should make provenance understandable without requiring users to understand the internal graph model.

**Potential implementation:** A simplified provenance graph for the MVP, with future integration opportunities for AiiDA.

---

## 3.6 ioChem-BD

**Primary users:** Computational chemists and research data managers  
**Main focus:** Computational chemistry data creation, curation, search, and publication.

Documentation: https://docs.iochem-bd.org/

### A. Typical user workflow

1. Create a project in the private Create module.
2. Organize calculations within projects and subprojects.
3. Upload calculation input, output, and supplementary files.
4. Select the corresponding computational format.
5. Process the calculation.
6. Review extracted information and visualization.
7. Generate reports or derived content.
8. Publish selected projects or calculations through Browse.
9. Find published data through chemistry-aware search.

### B. Main product structure

ioChem-BD separates functionality into three main modules.

**Create**

Private data management, upload, curation, and report generation.

**Browse**

Public discovery and access to published research data.

**Find**

Central chemistry-aware search.

The Create module organizes data using projects and calculations.

The Browse module uses communities, collections, and items.

### C. Scientific data representation

The platform can extract and display information such as:

- Calculation metadata.
- Computational method.
- Molecular geometry.
- Atomic information.
- Molecular properties.
- Program-specific calculation settings.

The platform also uses structured chemical representations such as CML for conversion and report generation.

### D. Strengths

- Computational chemistry specialization.
- Project and calculation hierarchy.
- Chemical-aware search.
- Scientific metadata extraction.
- Report generation.
- Visualization.
- Publication workflow.

### E. UX considerations

The separation between private curation and public publication is valuable.

Researchers can prepare and validate their work before publishing it.

The calculation-centered model also provides a clear way to associate input, output, graphics, and supporting documents.

### F. Lessons for our product

1. A calculation should be a scientific entity, not just a folder.
2. Input, output, and supplementary files should be grouped.
3. Calculation metadata should be searchable.
4. Reports should be generated from structured scientific data.
5. Publication should be a controlled workflow.
6. Private research organization and public sharing should be separate concerns.

**Potential implementation:** A Computational Chemistry plugin that introduces a Calculation entity and associates its related files, metadata, visualizations, and provenance.

---

## 3.7 Obsidian

**Primary users:** Knowledge workers, researchers, and writers  
**Main focus:** Local knowledge management and interconnected notes.

Documentation: https://obsidian.md/help

### A. Typical user workflow

1. Create or open a vault.
2. Create Markdown notes.
3. Add structured properties.
4. Link notes using internal links.
5. Search notes and properties.
6. Navigate backlinks.
7. Explore relationships through Graph View.
8. Extend functionality through plugins.

### B. Main UX concepts

**Vault**

A local folder containing notes and associated files.

**Properties**

Structured metadata associated with notes.

**Internal links**

Connections between notes.

**Backlinks**

References from other notes.

**Graph View**

A visual representation of note relationships.

**Templates**

Reusable note structures.

### C. Strengths

- Local-first storage.
- Portable Markdown files.
- Simple knowledge linking.
- Structured properties.
- Fast search.
- Plugin ecosystem.
- User-controlled folder organization.

### D. UX considerations

Obsidian makes knowledge linking relatively simple because notes are ordinary files.

However, its general-purpose note model does not inherently distinguish scientific concepts such as a chemical sample, reaction, calculation, instrument, or experimental measurement.

These entities require specialized schemas and validation.

### E. Lessons for our product

1. Scientific notes should be portable.
2. Internal links should connect scientific entities.
3. Backlinks should help users discover related research.
4. Graph visualization can support scientific exploration.
5. User-defined properties are valuable.
6. Plugins should extend functionality without locking users into a proprietary file format.

**Potential implementation:** A Scientific Knowledge module with Markdown notes, structured metadata, bidirectional links, and a graph-based exploration view.

---

# 4. Cross-Product Comparison

## 4.1 Capability Matrix

| Capability | Chemotion | eLabFTW | PASTA | NOMAD | AiiDA | ioChem-BD | Obsidian |
|---|---|---|---|---|---|---|---|
| Project organization | Strong | Partial | Strong | Strong | Partial | Strong | Strong |
| Scientific experiments | Strong | Strong | Strong | Partial | External | Partial | External |
| Chemical samples and reactions | Strong | Partial | Partial | Partial | Partial | Strong | External |
| Computational calculations | Partial | External | Partial | Strong | Strong | Strong | External |
| File metadata extraction | Partial | Partial | Strong / add-ons | Strong | Strong for managed data | Strong | Partial |
| General file browsing | Partial | Partial | Strong | Strong | External | Strong | Strong |
| Scientific provenance | Partial | Partial | Partial | Strong | Strong | Partial | Partial |
| Scientific visualization | Strong | Partial | Add-ons | Strong | Graph-oriented | Strong | Plugin-dependent |
| Templates | Strong / configurable | Strong | Partial | Partial | Workflow-based | Partial | Strong |
| Local-first desktop | Not primary | No | Strong | No | Local installation possible | No | Strong |
| Team collaboration | Strong | Strong | Integration-dependent | Strong | Infrastructure-dependent | Strong | Plugin-dependent |

**Interpretation:** This matrix represents documented product positioning and features, not a controlled feature test. Some capabilities are provided through integrations or specialized modules rather than built-in functionality.

---

## 4.2 Main UX Patterns Worth Adopting

| Pattern | Reference | Proposed adaptation |
|---|---|---|
| Project-centered workspace | PASTA-ELN | Main project dashboard |
| Domain-specific scientific entities | Chemotion | Scientific entity model |
| Reusable experiment templates | eLabFTW | General Template Engine |
| Drag-and-drop and folder scanning | PASTA-ELN | File indexing interface |
| Parser-based metadata extraction | NOMAD | Scientific File Engine |
| Provenance graph | AiiDA | Research relationship graph |
| Calculation-centered organization | ioChem-BD | Computational Chemistry plugin |
| Markdown and backlinks | Obsidian | Scientific Knowledge module |
| Controlled publication workflow | ioChem-BD | Research Output module |

---

# 5. Identified UX Problems to Avoid

These are design risks inferred from the benchmark, not claims that every referenced product necessarily suffers from them.

### 5.1 Excessive Scientific Terminology

Scientific entities are necessary, but exposing every technical concept to a new user can make onboarding difficult.

**Recommendation:** Use contextual actions, progressive disclosure, tooltips, and guided templates.

### 5.2 Rigid Folder Structures

A fixed folder structure cannot represent every research discipline or personal workflow.

**Recommendation:** Support customizable folder structures and project templates.

### 5.3 Treating Every File as an Attachment

A calculation output or spectrum is more than a document attached to a project.

**Recommendation:** Files should be able to become typed scientific records with metadata and relationships.

### 5.4 Treating Parsing as Mandatory

Unsupported formats must not become unusable.

**Recommendation:** Preserve and index original files even when parsing is unavailable.

### 5.5 Hiding Scientific History

Replacing a result or overwriting a file without retaining its origin can damage reproducibility.

**Recommendation:** Preserve file identity, checksums, history, and provenance.

### 5.6 Overcomplicated Navigation

A large number of scientific modules can overwhelm the interface.

**Recommendation:** Use a small number of top-level workspaces and contextual panels.

### 5.7 Making Collaboration Mandatory

Individual researchers should not need to configure a server to start a project.

**Recommendation:** Individual-first operation with collaboration-ready architecture.

---

# 6. Proposed UX Architecture

Based on the benchmark, the proposed application should have the following main navigation structure.

1. **Home**
   - Recent projects.
   - Recent files.
   - Pending tasks.
   - Recent activity.
   - Quick actions.

2. **Projects**
   - Project overview.
   - Subprojects.
   - Milestones.
   - Tasks.
   - Project members.

3. **Scientific Files**
   - File browser.
   - Indexed folders.
   - File types.
   - Processing status.
   - Metadata.
   - Related files.

4. **Scientific Knowledge**
   - Notes.
   - Formulas.
   - Reactions and mechanisms.
   - Literature.
   - References.

5. **Research Toolbox**
   - Scientific calculators.
   - Text utilities.
   - Citation utilities.
   - Unit conversion.

6. **Templates**
   - Official templates.
   - Personal templates.
   - Community templates in future versions.

7. **Reports**
   - Project reports.
   - Experimental reports.
   - Computational reports.
   - Export and printing.

8. **Settings and Plugins**
   - Plugin management.
   - Parser configuration.
   - Storage settings.
   - Backup.
   - User preferences.

Scientific domain modules should be activated as needed. For example, an experimental chemistry project may activate the Experimental Chemistry plugin, while a computational project may activate DFT and molecular dynamics plugins.

---

# 7. Recommended User Workflows

The following workflows should guide early wireframes and usability testing.

## Workflow A: Start a New Research Project

1. Open Home.
2. Select New Project.
3. Choose a project template.
4. Review the proposed folder structure and workflow.
5. Customize stages and metadata.
6. Create the project.
7. Link existing research folders or create new ones.
8. Begin adding files, notes, and tasks.

**Design requirement:** Project creation should not force users to move existing files.

## Workflow B: Add Existing Scientific Files

1. Open a project.
2. Select Add Folder or Link Existing Folder.
3. Select a directory.
4. Scan its contents.
5. Detect file types.
6. Extract available metadata.
7. Display parsing status and warnings.
8. Ask the user to confirm uncertain classifications.
9. Add discovered files to the project index.

**Design requirement:** The application should not silently modify or reorganize original files.

## Workflow C: Analyze a Computational Calculation

1. Add or detect a computational calculation.
2. Identify the main input and output files.
3. Associate supporting files.
4. Detect the software and calculation type.
5. Extract methods, basis sets, energies, convergence status, and other supported properties.
6. Show a structured summary.
7. Display the original output file.
8. Link the calculation to structures, plots, and related calculations.

**Design requirement:** Extracted information must be traceable to its source file and extraction process.

## Workflow D: Record an Experiment

1. Select an experimental project.
2. Create an experiment from a template.
3. Define samples and materials.
4. Record procedure and conditions.
5. Attach raw measurement files.
6. Add observations and results.
7. Link processed results and figures.
8. Record deviations, unsuccessful outcomes, and conclusions.

**Design requirement:** Failed or negative results must be valid scientific records.

## Workflow E: Find Previous Research

1. Open global search.
2. Search by text, file name, scientific property, or metadata.
3. Filter by project, file type, method, date, or scientific entity.
4. Open the result.
5. Inspect its metadata and relationships.
6. Navigate to related experiments, calculations, or publications.

**Design requirement:** Search must work across projects without requiring the user to remember the original folder location.

---

# 8. Requirements Derived from the Benchmark

The following requirements should be considered for the PRD.

| ID | Requirement | Priority | Target |
|---|---|---|---|
| UX-001 | Project-centered workspace | Must | MVP |
| UX-002 | Link existing local folders | Must | MVP |
| UX-003 | Drag-and-drop file support | Should | MVP |
| UX-004 | Scientific file classification | Must | MVP |
| UX-005 | Preserve unsupported files | Must | MVP |
| UX-006 | Display file metadata and processing status | Must | MVP |
| UX-007 | Reusable project templates | Must | MVP |
| UX-008 | Customizable metadata fields | Should | MVP |
| UX-009 | Link files and scientific entities | Must | MVP |
| UX-010 | Display basic provenance relationships | Must | MVP foundation |
| UX-011 | Markdown scientific notes | Should | MVP |
| UX-012 | Search across projects | Must | MVP |
| UX-013 | Scientific visualization | Should | MVP |
| UX-014 | Experiment templates | Should | Early release |
| UX-015 | Calculation-specific records | Should | Early release |
| UX-016 | Advanced graph visualization | Could | Later |
| UX-017 | Multi-user collaboration | Could | Later |
| UX-018 | Template community repository | Could | Later |

---

# 9. Recommended Usability Principles

The following principles should be treated as design constraints.

1. **Local-first:** Users should be able to work without an external server.
2. **Non-destructive:** Original files should remain unchanged unless the user explicitly requests an operation.
3. **Progressive disclosure:** Show advanced scientific controls when they are relevant.
4. **Scientific traceability:** Extracted values should have identifiable sources.
5. **Flexible organization:** Users can customize project and folder structures.
6. **Consistent interactions:** Similar operations should behave similarly across modules.
7. **Visible processing status:** Parsing and background jobs should never appear to be silently complete.
8. **Recoverability:** The application should provide backup and recovery mechanisms.
9. **Interoperability:** Prefer open and documented data formats.
10. **Optional intelligence:** AI must enhance workflows without being required for basic operation.

---

# 10. Validation Plan

The benchmark should be followed by practical tests before finalizing the PRD.

### 10.1 Test Dataset

Prepare a small representative dataset containing:

- ORCA input and output files.
- Gaussian input and output files.
- CIF files.
- XYZ files.
- IR spectra.
- NMR spectra.
- CSV measurement data.
- PDF papers.
- Supporting Information.
- Experimental notes.
- Molecular structures.
- Generated plots.

### 10.2 Test Scenarios

Ask representative researchers to complete these tasks:

1. Create a research project.
2. Link an existing folder.
3. Find a particular calculation.
4. Identify a calculation that failed to converge.
5. Find all files associated with a specific molecular structure.
6. Record an experiment using a template.
7. Connect a measurement to an experiment.
8. Find the origin of a published figure.
9. Export a project summary.

### 10.3 Evaluation Metrics

Measure:

- Task completion rate.
- Time to complete each task.
- Number of navigation steps.
- Number of user errors.
- User understanding of scientific relationships.
- Perceived ease of use.
- Ability to recover from failed operations.

Do not use these metrics as performance claims until actual user testing has been completed.

---

# 11. Final Recommendations

The benchmark suggests that the strongest product direction is not to build another general-purpose ELN.

Instead, the application should combine the most useful ideas from several product categories:

- Chemotion's scientific entities.
- eLabFTW's reusable experimental templates.
- PASTA-ELN's desktop and local-first workflow.
- NOMAD's parser-based scientific file processing.
- AiiDA's provenance model.
- ioChem-BD's computational data organization and publication workflow.
- Obsidian's portable knowledge management and linking experience.

The first version should remain focused.

Its primary user journey should be:

**Create Project → Link Research Files → Understand Scientific Data → Connect Results → Manage Research Progress.**

The application should make this journey easy before expanding into full laboratory management, advanced AI, or institutional collaboration.

---

## 12. Sources

### Chemotion ELN
- https://chemotion.net/docs/v3/eln/ui
- https://chemotion.net/docs/next/eln/ui/elements/samples
- https://chemotion.net/docs/next/eln/ui/elements/reactions

### eLabFTW
- https://doc.elabftw.net/docs/usage/user-guide/experiments/
- https://doc.elabftw.net/docs/usage/user-guide/templates/
- https://doc.elabftw.net/docs/usage/user-guide/intro/

### PASTA-ELN
- https://pasta-eln.github.io/pasta-eln/
- https://pasta-eln.github.io/pasta-eln/gui.html
- https://pasta-eln.github.io/pasta-eln/motivation.html

### NOMAD
- https://docs.nomad-lab.eu/tutorial/upload_publish.html
- https://docs.nomad-lab.eu/howto/manage/gui/upload.html

### AiiDA
- https://aiida.readthedocs.io/projects/aiida-core/en/stable/tutorials/basic.html
- https://aiida.readthedocs.io/projects/aiida-core/en/stable/howto/visualising_graphs/visualising_graphs.html

### ioChem-BD
- https://docs.iochem-bd.org/doc/guides/usage/create-module-walkthrough.html
- https://docs.iochem-bd.org/doc/guides/usage/good-publishing-practices/upload-and-check-calculations.html
- https://docs.iochem-bd.org/doc/whats-new.html

### Obsidian
- https://obsidian.md/help/properties
- https://obsidian.md/help/plugins/graph
- https://obsidian.md/help/plugins/search

---

**Document Status:** Research Draft  
**Next Step:** Convert validated benchmark findings into product requirements and MVP scope.
