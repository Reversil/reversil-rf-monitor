# Test report - 27 December 2026

## Integrated V1 and initial commit

The project owner confirmed the following results for initial commit [96f611b11fbee46a2afe44ab8ca6d3d68abed190](https://github.com/Reversil/reversil-rf-monitor/commit/96f611b11fbee46a2afe44ab8ca6d3d68abed190). Local HEAD matches that commit. GitHub verification, remote CI, and physical-host execution below are supplied evidence, not new executions from this Windows workspace.

| Check | Result |
| --- | --- |
| GitHub author | Artem Meleshko (art8888m) |
| SSH signature on GitHub | Verified |
| GitHub Actions | 4/4 passed: Ubuntu Python 3.10/3.13; Windows Python 3.10/3.13 |
| Physical-host regression | Debian 13, Python 3.13.5: 33 passed, 0 failures, 0 skipped in 0.090 seconds |
| Integrated packaged V1 hardware acceptance | PASS: ZTE AC2726, PySerial 3.5, QCDM interface 01 |
| Live collection | 30 samples, configured interval 0.5 seconds |
| Snapshot/station agreement | 30/30 |
| Vendor channel candidate correlation | 30/30 |
| Query errors / exit code | 0 / 0 |
| CSV / HTML export | PASS |
| ModemManager restoration | Active after test |
| Manual browser rendering / DEVICE TELEMETRY label | PASS, owner verified |
| Manual error/non-matching filter | PASS: 0 samples shown |

See [hardware acceptance](hardware-acceptance.md) for platform details, channel distribution, procedure, and scope.

## Artifact verification during documentation finalization

Actual `output/live.csv` and `output/live.html` passed content review and automated checks: 30 records plus CSV header, exact supplied channel distribution, all diagnostic channels matching, no query errors, all raw signal values zero, correct BC1 calculations, and two BC0 records with blank nominal frequency. All 30 HTML history rows match CSV values. Final channel is BC1 375; final nominal downlink is 1948.75 MHz, calculated only.

No sensitive identifiers, credentials, keys, private paths, raw modem captures, or proprietary binaries were found. Unchanged copies are preserved as [live-hardware.csv](../examples/live-hardware.csv) and [live-hardware.html](../examples/live-hardware.html). Byte equality and SHA-256 checksums were verified. HTML filter script behavior was also rechecked locally using a simulated DOM; visual browser testing was supplied by the owner, not repeated here.

The complete existing pytest suite was rerun using the current Windows `.venv` (Python 3.13.14, pytest 9.2.0): **32 passed, 1 skipped, 0 failed in 0.33 seconds**. The skip is `test_sysfs_identity`, which requires Linux sysfs/symlinks. No application code or tests changed. `git diff --check` passes.

## Earlier verification retained separately

| Check | Earlier result |
| --- | --- |
| Linux offline, Python 3.12.16, unittest | 33 passed; historical log in [test-run.txt](test-run.txt) |
| Windows 10, Python 3.13.14, pytest 9.2.0 | 32 passed, 1 skipped, 0 failed; supplied duration 0.85 seconds |
| Windows initial-commit preparation rerun | 32 passed, 1 skipped, 0 failed in 0.77 seconds |
| Offline demo | 30/30 matching samples, no query errors |
| Offline HTML rendering/filter | PASS, supplied release evidence |
| Offline HTML structure/script recheck | PASS: 30 rows, filter hides clean matches and retains synthetic errors/mismatches |
| Historical physical manual QCDM session | 30/30 agreement at channel 425; separate from integrated V1 |

The suite covers framing/CRC, escaping, malformed/checksum failures, DIAG errors, response correlation and lengths, replay, nominal mapping and withholding, missing/zero signal, mock serial transport and guards, CLI, CSV, and HTML generation. Timings describe different runs and are not performance benchmarks.

Offline examples reconstruct snapshot/station packets and replay one vendor response. Recorded hardware examples contain derived diagnostic telemetry from the integrated test. Both HTML examples are static reports, not streaming interfaces. Agreement does not establish physically independent RF measurements. No calibrated RSSI, actual RF reception, network registration, arbitrary tuning, spectrum analysis, receive-only operation, or RF silence is established.
