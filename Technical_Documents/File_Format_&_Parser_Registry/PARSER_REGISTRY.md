# File Format & Parser Registry

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

## 1. Rules

- Detection uses content first, then the extension. `.out` alone identifies nothing.
- Unknown files are accepted and listed as `unknown`.
- A parser error never blocks adding a file.
- Parsers only read files.
- Results record the parser ID and version.
- Values are stored with the unit used in the file.

## 2. Formats in Version 0.1

| Format | Detection | Output | Parser ID |
|---|---|---|---|
| QE pw.x output | `Program PWSCF v.` near the start | Metadata, structure | `qe.pw_output` |
| QE pw.x input | `&CONTROL` and `&SYSTEM` namelists | Settings, structure | `qe.pw_input` |
| CIF | `data_` block with cell or atom tags | Structure | `structure.cif` |
| XYZ | Atom count, comment line, atom lines | Structure | `structure.xyz` |
| CSV | `.csv` with a consistent delimiter | Table, plot | `table.csv` |
| Markdown, text | Extension | Preview, search | core |

## 3. `qe.pw_output`

### 3.1 Extracted Fields

| Key (namespace `qe`) | Unit | Source |
|---|---|---|
| version | | `Program PWSCF v.` |
| calculation | | Inferred (3.3) |
| n_atoms, n_types, composition | | Header and site list |
| ecutwfc, ecutrho | Ry | `kinetic-energy cutoff`, `charge density cutoff` |
| n_kpoints | | `number of k points` |
| xc_functional | | `Exchange-correlation` |
| dispersion | | `Parameters for Dispersion` block |
| scf_converged | | `convergence has been achieved` or `convergence NOT achieved` |
| bfgs_converged, bfgs_steps | | `bfgs converged in` |
| total_energy | Ry | Last line starting with `!` |
| final_enthalpy | Ry | `Final enthalpy` |
| fermi_energy | eV | `Fermi energy` |
| total_force | Ry/au | `Total force` |
| pressure | kbar | `P=` |
| wall_time | | `PWSCF : ... WALL` |
| run_status | | Section 3.2 |

A missing field stays empty. The parser does not guess it.

### 3.2 Run Status

Apply the first matching rule.

| Status | Rule | Tested |
|---|---|---|
| error | `Error in routine` | No |
| not_converged | Last SCF not converged, or BFGS stopped without converging | No |
| incomplete | No `JOB DONE` (running or interrupted) | No |
| converged | SCF converged, and BFGS converged for optimizations | Yes |

`JOB DONE` alone never means converged. A `c_bands` warning is shown as a warning, not a failure.

### 3.3 Calculation Type

| Type | Rule | Tested |
|---|---|---|
| vc-relax | BFGS output and `Final enthalpy` | Yes |
| relax | BFGS output without `Final enthalpy` | No |
| scf | No BFGS output | Yes |

Other types (nscf, bands, md) are reported as `unknown` in version 0.1.

## 4. Comparing Calculations

Before comparing energies, show differences in composition, cutoffs, k-points, functional, dispersion and pseudopotentials.

## 5. Test Data

`Operational_Documents/Sample_Dataset/quantum_espresso/`

Missing samples: not converged, interrupted, error, relax, other pw.x outputs.

## 6. Open Decisions

1. Own line-based parser, or reuse of ASE for structures.
2. Recognition of `.save` folders and large binary files.

## 7. Recognized Only in Version 0.1

These files are categorized by extension and not parsed.

| Extensions | Category |
|---|---|
| .dsw | UV-Vis |
| .spa | FTIR |
| .opju | Plot projects |
| .rd | XRD |
| .zip, .rar | Archives (not unpacked) |

Reading `.dsw` is a candidate. Existing libraries must first be checked for license and accuracy.

## 8. Kinetics from CSV (SR-19)

- The user selects time, value and the zero-time point.
- C/C0 is taken as A/A0 at a fixed wavelength, assuming the Beer-Lambert law holds and no other species absorbs there.
- k is the slope of ln(C0/C) against time. R² and the used points are shown.
