# Template Specification

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

## 1. Scope

A template defines the starting content of a project. It is data only and never contains executable code.

## 2. Format

One UTF-8 JSON file per template. `periodic-dft.json` in this folder is the reference example.

| Field | Required | Content |
|---|---|---|
| schema_version | yes | Version of this specification |
| id | yes | Unique, namespaced |
| version | yes | Semantic version |
| name, description | yes | Shown to the user |
| project_type | yes | computational, experimental, writing, other |
| categories | yes | List of names; a category may have children |
| stages | yes | Ordered list with title and tasks; becomes milestones and tasks |
| folders | no | Relative folders to create |
| plugins | no | Recommended plugin IDs |

## 3. Behavior

- The template is applied once, when the project is created. Later template changes do not affect existing projects.
- The project stores template_id and template_version.
- Everything created from a template can be renamed, added or removed.
- A missing plugin gives a warning and does not block project creation.
- A project can be saved as a new personal template. Files, notes and results are not included.

## 4. Validation

A template is rejected, with a clear message, if a required field is missing, the schema version is unsupported, or a folder path is absolute or contains `..`.

## 5. Templates in Version 0.1

| Template | Stages |
|---|---|
| Periodic DFT | Structure setup, optimization, SCF, electronic properties, analysis |
| Synthesis | Planning, reaction, purification, characterization, analysis |
| Photocatalysis | Preparation, characterization, optimization, kinetics and scavengers, reusability, writing |
| Writing and translation | Sources, outline, draft, revision, submission |

## 6. Deferred

Forms and custom fields, stage dependencies, automatic completion rules, report definitions, marketplace, signing.
