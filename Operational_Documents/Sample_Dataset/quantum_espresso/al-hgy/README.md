# Quantum ESPRESSO Sample Outputs: C23Al

Real pw.x outputs of a 24-atom cell (23 C, 1 Al), published with the permission of the author. Used as parser test data.

## Expected Values

| Field | scf.out | vcrelax1.out | vcrelax2.out |
|---|---|---|---|
| pw.x version | 6.4.1 | 6.7MaX | 6.7MaX |
| Calculation | scf | vc-relax | vc-relax |
| SCF converged | yes | yes | yes |
| BFGS converged | not applicable | yes | yes |
| BFGS steps | not applicable | 1 | 37 |
| Final total energy (Ry) | -269.59155554 | -269.50782589 | -269.59172036 |
| Final enthalpy (Ry) | not applicable | -269.5078243586 | -269.5910885776 |
| Fermi energy (eV) | -3.5355 | -3.3657 | -3.5888 |
| Cutoff, wavefunction / density (Ry) | 50 / 500 | 50 / 500 | 50 / 500 |
| k-points | 34 | 13 | 13 |
| Dispersion | Grimme-D2 | Grimme-D2 | Grimme-D2 |

## Parser Pitfalls

- For vc-relax, the final energy comes from the "Final scf calculation" block, not from the last optimization step.
- "JOB DONE" does not imply convergence.
- A "c_bands: eigenvalues not converged" warning alone is not a failed run.
- scf.out prints "DFT-D3 stress" although the correction used is Grimme-D2.
