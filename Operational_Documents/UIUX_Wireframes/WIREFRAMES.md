# UI/UX Wireframes

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29

## 1. Principles

- The project is the center of navigation.
- Every main screen shows what to do next.
- Automatic results are marked as suggestions and can be corrected.
- Status uses text or an icon, not color alone.

## 2. Flow

Projects → New project → Overview → Files / Progress / Notes / History

## 3. Projects (SR-01)

```text
+----------------------------------------------------------+
| Projects                     [New project] [Open folder] |
+----------------------------------------------------------+
| Al-doped HGY      Periodic DFT    3/5 stages    today    |
| Ligand synthesis  Synthesis       1/5 stages    2 d ago  |
+----------------------------------------------------------+
```

"New project" asks for name, location and template.

## 4. Project Layout and Overview (SR-09, SR-10)

```text
+-----------+----------------------------------------------+
| Overview  | Al-doped HGY                 [Search      ]  |
| Files     |----------------------------------------------|
| Progress  | Stages  [done][done][now][ ][ ]              |
| Notes     | Next:   Run SCF on the optimized structure   |
| History   | Needs attention: 1 missing linked file       |
|           | Recent: vcrelax2.out added                   |
+-----------+----------------------------------------------+
```

## 5. Files (SR-02 to SR-07)

```text
+-------------+----------------------------+---------------+
| All         | [Add files] [Link folder]  | vcrelax2.out  |
| Structures  |----------------------------| QE output     |
| Inputs      | vcrelax1.out   converged   | converged     |
| Outputs     | vcrelax2.out   converged   | E (Ry) ...    |
| Pseudopot.  | scf.out        converged   | [Structure]   |
| Figures     |                            | [Add note]    |
| Unknown     |                            |               |
+-------------+----------------------------+---------------+
```

Dropping files on the list copies them. For large files a dialog suggests linking.

## 6. Progress (SR-09)

```text
| Pending      | In progress | Completed      | Failed / Redirected |
| Band struct. | SCF         | vc-relax       | Old initial cell    |
```

A converged result can suggest completing a task: [Confirm] [Dismiss].

## 7. Compare Calculations (proposed)

```text
| Record     | Status    | E total (Ry)  | k-points | Dispersion |
| vc-relax 1 | converged | -269.50782589 | 13       | D2         |
| vc-relax 2 | converged | -269.59172036 | 13       | D2         |
! Settings that differ between selected rows are highlighted.
```

## 8. States to Design

Empty project, parsing in progress, parse failed, missing linked file, unknown format.
