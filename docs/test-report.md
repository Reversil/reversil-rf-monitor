# Software verification - 27 December 2026

| Check | Result |
| --- | --- |
| Linux offline, Python 3.12.16, unittest suite | 33 passed (historical; see test-run.txt) |
| Windows 10, Python 3.13.14, pytest 9.2.0 | 32 passed, 1 skipped, 0 failed |
| Confirmed Windows test duration supplied for this release | 0.85 seconds |
| Fresh Windows pytest run during initial-commit preparation | 32 passed, 1 skipped, 0 failed in 0.77 seconds |
| CRC reference and known request vectors | PASS |
| Byte escaping, delimiters, malformed/checksum failure | PASS |
| Error replies, response correlation and exact lengths | PASS |
| Replay / nominal frequency / consistency / missing signal | PASS |
| Mock serial request / timeout / whitelist and hardware guards | PASS |
| CLI demo / CSV export / HTML generation | PASS |
| Offline demo | 30/30 matching samples, no query errors; rechecked during preparation |
| HTML dashboard rendering and error-filter check | PASS (confirmed release result) |
| HTML structure and JavaScript filter recheck | PASS for included example and fresh output; see below |
| Historical physical QCDM session | 30/30 standard channel agreement (historical evidence only) |
| Integrated hardware acceptance | PENDING; packaged V1 against physical modem not run |
| GitHub Actions | Configured; remote execution not verified |
| Visual browser interaction recheck during preparation | Not run |

The Linux result is supported by the existing unittest log in [test-run.txt](test-run.txt); it was not rerun in this Windows workspace. The 0.85-second Windows duration and dashboard rendering PASS are confirmed release results supplied by the project owner. The fresh local run used the existing `.venv` with `python -m pytest -q`; its duration was 0.77 seconds. Timings describe separate runs.

The complete existing suite contains 33 tests. Windows skips `test_sysfs_identity` because it requires Linux sysfs and symlinks; all other 32 tests pass. No tests were added, removed, or modified during initial-commit preparation.

The fresh offline CLI run generated 30 CSV records with `source=demo`, matching snapshot/station channels, and no query errors. HTML checks found 30 nine-cell data rows and explicit offline notices in both `examples/demo.html` and the newly generated dashboard. The embedded JavaScript filter was executed with a simulated DOM: it hides all matching error-free rows, restores all rows, and retains a synthetic error and a mismatched row. This is a structural and script-behavior check, not a new visual browser rendering test. Local verification helpers and outputs are under ignored `output/`.

Offline examples include reconstructed snapshot and station packets and a single captured vendor packet. Repeated samples validate the processing pipeline; they are not new RF measurements. Nominal frequency is calculated, raw signal is uncalibrated, and neither receive-only radio operation nor spectrum analysis has been verified or claimed.
