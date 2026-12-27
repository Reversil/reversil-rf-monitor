# Changelog

## 1.0.0 - 2026-12-27

Initial V1 diagnostic monitoring release. Release publication and tagging are subject to owner approval.

- Allowlisted ZTE AC2726 QCDM diagnostic polling, strict framing/response checks, guarded Linux serial access, and derived CSV/static HTML reporting.
- Offline synthetic/replayed demo and existing 33-test regression suite.
- Initial commit `96f611b11fbee46a2afe44ab8ca6d3d68abed190`: Artem Meleshko (art8888m), GitHub-verified SSH signature and 4/4 GitHub Actions jobs passed on Ubuntu/Windows with Python 3.10/3.13, as confirmed by the project owner.
- Integrated V1 acceptance PASS on Debian 13, Python 3.13.5, PySerial 3.5, ZTE AC2726: 30/30 diagnostic channel agreement, vendor candidate correlation in all 30 records, zero query errors, exit code 0, CSV/HTML export successful, and ModemManager restored to active.
- Physical-host regression: 33 passed, zero failures/skips in 0.090 seconds, as recorded by the project owner.
- Privacy-reviewed, unchanged recorded hardware CSV/HTML examples, distinguished from offline demo fixtures. See [hardware acceptance](docs/hardware-acceptance.md) and [test report](docs/test-report.md).
- MIT License, Copyright (c) 2026 Artem Meleshko; responsible-use and third-party intellectual-property disclaimers retained.

No application functionality changes accompany this documentation finalization. Nominal frequency is calculated and raw signal is uncalibrated. Acceptance does not establish calibrated RSSI, actual RF reception, network registration, physically independent RF measurements, arbitrary tuning, spectrum analysis, receive-only operation, or verified RF silence.
