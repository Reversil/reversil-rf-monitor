# Release documentation audit - 27 December 2026

Target: https://github.com/Reversil/reversil-rf-monitor

## Baseline and evidence

Initial commit: `96f611b11fbee46a2afe44ab8ca6d3d68abed190`, matching local HEAD. The owner confirmed GitHub author Artem Meleshko (art8888m), a Verified SSH signature, and 4/4 GitHub Actions jobs passed on Ubuntu/Windows with Python 3.10/3.13. These remote results were supplied by the owner; no remote mutation or new signing operation was performed during documentation finalization.

Initial preparation reviewed six Python package files, the existing 33-test suite, metadata, CI, documentation, examples, generated output, and hidden/local metadata. The workspace was then initialized on main with the HTTPS origin and its 20 publication files were checked before the initial commit. That work is historical context; the current documentation update records subsequent integrated hardware acceptance.

## Source and scope

The package separates framing/parsing, sampling and fixtures, guarded serial transport, reporting, and CLI entry points. Offline runtime dependencies are empty; PySerial is optional for hardware and pytest for testing. Live requests remain limited to three diagnostic queries. Response CRC/length checks, serial size/time bounds, explicit device confirmation, USB identity checks, ModemManager guarding, and exclusive serial access are unchanged.

No application code, tests, dependency metadata, license, or copyright changed during this finalization. MIT and responsible-use/third-party IP notices are retained. Hardware acceptance now records the owner's actual packaged V1 run; mocks alone are not presented as hardware evidence.

## Hardware artifact audit

The supplied `output/live.csv` and `output/live.html` were read and reviewed before copying. Automated assertions checked the exact ten-column CSV schema, 30 records plus header, UTC timestamps on 2026-12-27 in increasing order, source=live, reported band/channel distribution, snapshot/station agreement, vendor candidate correlation, raw signal zero, empty query errors, all BC1 nominal calculations, and two blank BC0 nominal frequencies. All 30 nine-cell HTML history rows correspond exactly to CSV. The final HTML summary reports BC1 channel 375 and calculated 1948.75 MHz, 30/30 agreement, and zero error samples. HTML has no per-row nominal-frequency column.

Content inspection and pattern scans found no subscriber/equipment identifiers, credentials, private keys, personal contact addresses, private machine paths, raw packet captures, or proprietary binaries. Public model names and UTC diagnostic timestamps are intentional context. HTML has no external resource links; its inline script implements local filtering. Its DEVICE TELEMETRY label and diagnostic/RF limitation notices were retained unchanged. Local script execution with a simulated DOM confirmed that all 30 clean matching rows are hidden by the filter and restored on toggle. Manual browser rendering and the filter result of 0 samples shown were supplied and confirmed by the owner.

Unchanged byte-for-byte copies were preserved after the audit:

| Example | SHA-256 of supplied artifact and copy |
| --- | --- |
| `examples/live-hardware.csv` | `089b2b6aa16fc6f3491686de4f12d5ece10dbda9f25e30b19d5d609534aafbee` |
| `examples/live-hardware.html` | `ab47821ff51486688f57d7162ff99e9cc2ef6a15f36fc60b1f2407643ac45f1e` |

These are derived recorded hardware telemetry exports. The original offline demo remains synthetic/replayed and unchanged. Both HTML reports are static files with local filtering, not live streaming interfaces. The historical channel-425 research session remains distinct from the integrated V1 run.

## Exclusions and privacy boundaries

Local IDE metadata contains workstation paths/IDE identifiers; the environment contains interpreter paths and dependency binaries. `.idea`, `.venv`, cache, bytecode, egg-info, and `output/` remain excluded. Existing ignore rules also cover common credentials, SSH keys, firmware, drivers, and backups. Only the audited copies are intended for publication. No new raw captures, proprietary assets, keys, credentials, or machine paths are included.

HTML escapes data, but diagnostic errors in other exports could contain paths or device details. This audit covers these particular files, not every future export. Pattern scans cannot guarantee detection of every renamed secret or identifier. Strict observed payload lengths may reject other firmware revisions.

## Changes and verification

| File | Finalization |
| --- | --- |
| `README.md` | PASS status, separate linked demo/hardware examples, static-report explanation, evidence boundaries |
| `docs/hardware-acceptance.md` | Physical platform, PASS record, distribution, artifact audit, retained reproduction procedure |
| `docs/test-report.md` | Supplied CI/signature/physical-host results, fresh local pytest, artifact checks, historical results |
| `docs/precommit-audit.md` | Current audit, provenance, privacy scope, copy checksums, and limitations |
| `docs/protocol.md` | Integrated correlation evidence separated from historical research and measurement claims |
| `SECURITY.md` | Update obsolete pending acceptance statement; preserve reporting/privacy guidance |
| `CHANGELOG.md` | Initial V1 release record and acceptance evidence |
| `examples/live-hardware.csv` | Unchanged reviewed derived telemetry copy |
| `examples/live-hardware.html` | Unchanged reviewed static report copy |

Full existing local pytest: Windows Python 3.13.14 / pytest 9.2.0, 32 passed, 1 Linux-only skip, 0 failed in 0.33 seconds. Physical-host regression supplied by owner: Debian 13 / Python 3.13.5, 33 passed, 0 failed/skipped in 0.090 seconds. `git diff --check` passes. Final review is limited to documentation and the two audited examples; generated audit helpers remain ignored under output/.

## Remaining limitations and readiness

Integrated diagnostic/export acceptance is complete for the tested setup and interface 01. Other devices, firmware, and interface 03 are not covered by that acceptance. Raw signal remains uncalibrated; nominal frequency is a calculation and BC0 mapping is unsupported. Diagnostic sources are not established as physically independent RF measurements. No calibrated RSSI, actual RF reception, network registration, arbitrary tuning, spectrum analysis, receive-only radio operation, TX isolation, or RF silence is established.

Documentation and audited examples are ready for owner review for V1 release preparation within these limits. Private vulnerability-reporting availability has not been verified. No commit, push, tag, release publication, or visibility change was performed during finalization; approval is still required.
