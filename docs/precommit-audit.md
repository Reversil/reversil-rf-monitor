# Initial-commit preparation audit - 27 December 2026

Target: https://github.com/Reversil/reversil-rf-monitor

## Scope and structure

Reviewed all six Python package files, the existing 33-test suite, project metadata, CI workflow, documentation, included CSV/HTML examples, and generated output. Inventoried hidden files and local metadata as well. No project AGENTS.md was found. At the initial preparation stage the workspace had no `.git` directory. Local initialization and index verification were subsequently authorized; see the local Git verification section below.

The package separates protocol framing/parsing, sampling and fixtures, guarded serial transport, reporting, and CLI entry points. Runtime dependencies are empty for offline use; pyserial is an optional hardware dependency and pytest an optional test dependency. CI defines Windows/Linux jobs for Python 3.10 and 3.13; remote success has not been verified.

## Source review

- Framing validates CRC, escapes, delimiters, and observed response lengths. The serial transport bounds frame size and has a timeout. These checks validate diagnostic framing, not cryptographic authenticity.
- Live requests are limited to snapshot, station, and vendor-status queries. Live initialization requires explicit confirmation, matching USB/interface identity, an inactive ModemManager status, and exclusive serial access. No hardware execution was performed in this audit; mocked tests do not prove real-device safety or acceptance.
- Demo mode uses reconstructed snapshot/station fixtures and one historical vendor response. CSV source labels and HTML notices distinguish replay from hardware telemetry. Included examples contain 30 demo records, not RF captures.
- Nominal frequency is calculated only for supported, matching channel fields. Raw vendor signal is not calibrated power. No verified receive-only operation, TX isolation, or spectrum analysis is claimed.
- HTML escapes data values. Exports include diagnostic error text, which can carry local paths or details from the OS; sharing still requires manual review. Derived-field selection is not a general-purpose anonymization guarantee.
- Strict observed payload lengths may reject other firmware revisions. Integrated physical hardware testing remains pending. No source-code or test behavior changes were needed for this preparation.

## Sensitive-file review

Reviewed project file contents and names for credentials, private-key markers, token patterns, personal contact details, local paths, equipment/subscriber identifiers, and proprietary asset types. No credentials, private keys, proprietary binaries, or subscriber/equipment identifiers were found in the intended publication files. Public USB VID/PID, interface numbers, model names, channel values, and fixture/test timestamps are technical context, not unique device identifiers. The requested copyright holder name is intentional public attribution.

Local `.idea` metadata contains a workstation path and IDE identifiers; `.venv` contains interpreter paths and third-party executable/dependency files. These are excluded and must not be published. Cache, bytecode, egg-info, and generated output are also excluded. Dependencies and their bundled binaries were not treated as original project assets or exhaustively audited for vulnerabilities.

Expanded `.gitignore` covers the requested environment/IDE/cache/output paths, common credential and private-key names, and proprietary firmware/driver directories and file types. Ignore rules cannot detect every renamed secret or archive and do not untrack existing files. A final staged-file review remains necessary when a Git repository is available. This content and pattern review is not a guarantee that every possible secret or identifier can be detected.

## Reviewable changes

| File | Change |
| --- | --- |
| `.gitignore` | Exclude IDE files, credentials, keys, firmware, drivers, and device backups in addition to existing environment/cache/output rules |
| `LICENSE` | Standard MIT text with Copyright (c) 2026 Artem Meleshko |
| `README.md` | Research purpose, responsible use, disclaimer, third-party IP, MIT reference, and clearer historical/demo/hardware distinctions |
| `SECURITY.md` | Supported version, private reporting guidance, hardware boundaries, and export privacy guidance |
| `pyproject.toml` | Include README and MIT license file in package metadata |
| `docs/test-report.md` | Confirmed release results, fresh Windows results, verification methods, and pending hardware acceptance |
| `docs/precommit-audit.md` | This audit, findings, scope, and remaining review steps |

See [test-report.md](test-report.md) for results and their provenance. Verification regenerated local `output/samples.csv` and `output/dashboard.html` and added local verification helpers under ignored `output/`; these are not release files. Included examples were retained unchanged. Three trailing spaces in the historical Linux test log were removed during index whitespace verification; its test results and timestamps are unchanged.

## Remaining review

Integrated hardware acceptance and independent RF behavior validation remain outstanding. Visual browser rendering was not rerun during this audit; the supplied rendering PASS is distinguished from fresh structural/JavaScript checks. GitHub Actions execution and private vulnerability-reporting availability have not been verified. No commit, push, publication, or visibility change was performed.

## Local Git verification

Initialized a new local repository on `main` and configured `origin` as `https://github.com/Reversil/reversil-rf-monitor.git`. The root matches this project's directory. There is no existing commit history in this newly initialized repository; the remote was not contacted.

Effective author and committer identity use the owner's configured name and GitHub noreply email. Inherited configuration selects SSH signing and enables automatic commit and tag signing. The configured private/public key files and OpenSSH tools exist; key contents were not read or staged. No signing operation was attempted, so key usability and GitHub signature verification remain untested. No global Git configuration was modified.

Actual `git check-ignore --verbose` checks cover environment, IDE, cache, egg-info, output, credentials, private keys, firmware, drivers, vendor files, and device backups. Only the 20 intended publication files are staged. The index was reviewed using its file list, diff statistics, whitespace checks, and content scans for credentials, private keys, local paths, sensitive identifiers, and binary/vendor assets. Local environment, IDE, cache, and output directories remain ignored. Approval is still required before committing or pushing.
