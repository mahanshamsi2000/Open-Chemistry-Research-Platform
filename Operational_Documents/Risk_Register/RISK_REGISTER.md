# Risk Register

**Version:** 0.1  
**Status:** Draft  
**Date:** 2026-12-29  
**Owner:** Project maintainer (all risks)

P = probability, I = impact (L, M, H).

| ID | Risk | P | I | Mitigation | Contingency | Status |
|---|---|---|---|---|---|---|
| R-01 | Version 0.1 scope is too large for one developer | H | H | Build one complete workflow first | Move templates or plugins to a later release | Open |
| R-02 | Packaging Python and scientific libraries fails on some platforms | M | H | Build a small Tauri and Python prototype on three systems early | Reduce dependencies or change the packaging method | Open |
| R-03 | Data loss or corruption of files or databases | L | H | Never modify originals; transactions; tested backup and restore | Restore from backup; rebuild the central index | Open |
| R-04 | Quantum ESPRESSO outputs differ between versions and run types | H | M | Test with real samples from several versions | Show the raw file and report partial parsing | Open |
| R-05 | Experimental features do not match real needs | H | H | Interview experimental researchers and collect real samples | Limit experimental support to core features | Open |
| R-06 | Not enough advance over existing tools for publication | M | H | Compare hands-on with AiiDA, NOMAD and PASTA-ELN before building parsers | Narrow the contribution or change the venue | Open |
| R-07 | Not enough development history or use at submission time | M | M | Commit regularly, release early, invite testers | Delay submission | Open |
| R-08 | Large files fill the disk or slow the application | H | M | Suggest linking; hash in background jobs | Make copying and hashing limits configurable | Open |
| R-09 | A dependency license conflicts with Apache-2.0 | M | M | Check each license before adding it | Replace it or isolate it in an optional plugin | Open |
| R-10 | SQLite is damaged in cloud-synced or network folders | M | H | Warn the user; take safe backups | Restore the project database | Open |
| R-11 | Unpublished or sensitive research data reaches the public repository | M | H | Use only synthetic or permitted samples; review before commit | Remove from history; treat the data as exposed | Open |
| R-12 | Third-party plugins run harmful code | L | H | Built-in plugins only in version 0.1 | Disable external loading | Deferred |

Review this register at each milestone.
