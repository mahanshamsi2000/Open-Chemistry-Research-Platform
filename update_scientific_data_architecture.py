
from pathlib import Path
from datetime import datetime
import shutil
import sys

ROOT = Path(__file__).resolve().parent

DOCUMENTS = {
    "PRD": {
        "path": ROOT / "Strategic_and_Product_Documents"
        / "PRD" / "PRD.md",
        "marker": "<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->",
        "content": r"""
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
"""
    },
    "Technical Architecture": {
        "path": ROOT / "Technical_Documents"
        / "Technical_Architecture" / "TECHNICAL_ARCHITECTURE.md",
        "marker": "<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->",
        "content": r"""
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
"""
    },
    "ERD & Data Model": {
        "path": ROOT / "Technical_Documents"
        / "ERD_&_Data_Model" / "ERD.md",
        "marker": "<!-- SCIENTIFIC_DATA_ECOSYSTEM_AMENDMENT -->",
        "content": r"""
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
"""
    }
}


def update_document(name, config):
    path = config["path"]
    marker = config["marker"]

    if not path.exists():
        print(f"[ERROR] Missing document: {path}")
        return False

    original = path.read_text(encoding="utf-8")

    if marker in original:
        print(f"[SKIP] Amendment already exists: {name}")
        return True

    backup = path.with_name(
        path.name + ".backup_" +
        datetime.now().strftime("%Y%m%d_%H%M%S")
    )
    shutil.copy2(path, backup)

    updated = original.rstrip() + "\n\n" + config["content"].strip() + "\n"
    path.write_text(updated, encoding="utf-8")

    print(f"[UPDATED] {name}")
    print(f"         Backup: {backup.name}")
    return True


def main():
    print("Scientific Data Architecture Amendment")
    print("--------------------------------------")

    missing = [
        str(cfg["path"])
        for cfg in DOCUMENTS.values()
        if not cfg["path"].exists()
    ]

    if missing:
        print("\nThe following required documents are missing:")
        for item in missing:
            print(f" - {item}")
        print("\nRun this script from the project root and check file names.")
        sys.exit(1)

    failures = []
    for name, config in DOCUMENTS.items():
        if not update_document(name, config):
            failures.append(name)

    if failures:
        print("\nSome documents could not be updated:")
        for name in failures:
            print(f" - {name}")
        sys.exit(1)

    print("\nAll amendments processed successfully.")
    print("Review the changes before committing them.")


if __name__ == "__main__":
    main()

