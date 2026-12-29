# Competitive Research

**Version:** 0.2  
**Status:** Draft  
**Date:** 2026-12-30

Desk research only. No tool below has been tested hands-on yet. Earlier notes are in `archive/` and were not all rechecked.

## 1. Closest Tools

| Tool | What it does well | Possible gap for our users (to verify) |
|---|---|---|
| PASTA-ELN | Local-first desktop ELN, extractors, on-disk structure | Periodic DFT series comparison, stage progress, kinetics |
| AiiDA and AiiDAlab QE app | Workflows, provenance, running and analyzing QE | Heavy for organizing existing files; no experimental project view |
| NOMAD and NOMAD Oasis | Parsing and searching materials data | Server-based; oriented to data publication |

Other tools (Chemotion, eLabFTW, openBIS) are covered in the archived notes.

## 2. Candidate Contribution (hypothesis)

A project workspace for chemistry that shows progress and organizes computational and experimental work together, with comparison of existing calculations and simple kinetics.

Local-first operation and plugins are not differentiators by themselves.

## 3. Hands-on Test

Run the same tasks in each tool and record time, steps and failures:

1. Create a project and add three QE outputs.
2. Compare energies and settings of the three calculations.
3. Add a CSV time series and fit a rate constant.
4. See what is finished and what comes next.

## 4. Decision Rule

If an existing tool does these tasks well, consider contributing a plugin to it instead of building that part.

## 5. Missing

User interviews and documented pain points; template ecosystem analysis.

## Sources

- https://advanced.onlinelibrary.wiley.com/doi/10.1002/adem.202503181
- https://pypi.org/project/pasta-eln/
- https://arxiv.org/html/2507.19670v1
- https://nomad-lab.eu/prod/v1/docs/explanation/processing.html
