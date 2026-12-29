# Vision & Scope

**Product:** Open Chemistry Research Platform  
**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

Items marked *(proposed)* are not yet decisions.

## 1. Problem Statement

Chemistry research produces many kinds of files, notes, tasks and results. They are usually scattered across folders, where project status lives in folder names and memory, and information and history are easily lost. This applies to computational and experimental work, and to writing projects such as papers, books and translations.

## 2. Vision

A local-first, open-source research workspace for chemistry, where every project is created, organized and followed from its first day.

## 3. Product Definition

The **Project** is the central unit. A researcher creates a project, adds files to it, and keeps notes, tasks, progress and history in the same place.

| Layer | Responsibility |
|---|---|
| Core | Projects, file organization, notes, stages and tasks, history, search, backup |
| Templates | Categories and stages for each project type |
| Plugins | Chemistry-specific parsing, views and analysis |

Connecting existing folders is supported, but it is a secondary workflow.

## 4. Target Users

- Computational chemistry researchers and graduate students.
- Experimental chemistry researchers and graduate students.
- Developers who extend the core with plugins.

Individual use comes first.

## 5. Goals

1. Keep every project organized with minimal effort.
2. Prevent loss of files, context and research history, including failed attempts.
3. Make project status visible.
4. Provide a reusable core that other developers can build on.
5. Publish the software as a JCIM Application Note.

## 6. Scope of Version 0.1 *(proposed)*

- Create a project from a template.
- Add files and view them by category, without altering their content.
- Notes on projects and files (Markdown).
- Stages, tasks and a progress view, including failed and changed-direction states.
- Project history of actions and decisions.
- Search and backup.
- Templates: periodic DFT, synthesis, writing and translation.
- Plugins: Quantum ESPRESSO parser and periodic structure view; basic spectrum and table plot.
- Added files are copied into the project by default; large files can be linked (see ADR-001).
- English interface with translation files; Persian text and paths supported (ADR-004).
- Comparison table of calculations, with differences in settings highlighted.
- Duplicate file report.
- Pseudo-first-order kinetics from CSV data.
- Photocatalysis template.
## 7. Later

Publication and Supporting Information packages, formula and mechanism library, literature management, more parsers, remote and HPC access, laboratory resources and budget, team features, template marketplace, optional AI.

## 8. Non-Goals

- Running or scheduling calculations in version 0.1.
- Replacing full ELNs, workflow engines such as AiiDA, or reference managers.
- Requiring a server, cloud account or AI service.

## 9. Success Criteria *(proposed)*

- A researcher can run one real computational and one real experimental project in the application.
- Researchers other than the author use it and give feedback.
- A developer can add a parser without changing the core.
- Publication readiness: public repository with at least six months of active development, installation and workflow documentation, and evidence of use. Verify against the current JCIM guidelines before planning.

## 10. Assumptions and Constraints

- One developer with variable available time.
- Target platforms: Linux, Windows, macOS.
- Experimental needs are not yet validated with experimental researchers.

## 11. Open Questions

None at this stage.
