# Reversil RF Monitor v1.0.0

An embedded QA research project: documenting a diagnostic protocol from a legacy ZTE AC2726 USB CDMA/EVDO modem and building a reproducible host-side monitoring interface. Live mode sends allowlisted diagnostic queries over USB; it does not establish receive-only radio operation.

**Status:** integrated V1 hardware acceptance **PASS** on Debian 13 (2026-12-27): 30/30 snapshot/station channel agreement, vendor candidate correlation in all samples, zero query errors, successful CSV/HTML export. Initial-commit GitHub Actions passed all four Ubuntu/Windows Python 3.10/3.13 jobs. This is **not an SDR or a spectrum analyzer**. See the [acceptance record](docs/hardware-acceptance.md) and [test report](docs/test-report.md) for evidence and limitations.

## Demo (no modem or installation required)

Python 3.10+ on Windows or Linux:

```bash
python -m reversil_rf_monitor demo --samples 30 --interval 0 --csv output/samples.csv --html output/dashboard.html
```

Open `output/dashboard.html` in a browser. Or download and open the included [offline demo HTML](examples/demo.html); its [CSV](examples/demo.csv) uses `source=demo`. The demo replays one captured vendor response; snapshot and station packets are reconstructed from observed channel values. Repeated records demonstrate the pipeline, not live RF measurements.

## Recorded hardware telemetry

Download and open the [hardware telemetry HTML](examples/live-hardware.html), labeled **DEVICE TELEMETRY**, or inspect its [CSV](examples/live-hardware.csv), labeled `source=live`. These unchanged derived exports record the integrated V1 test on the ZTE AC2726 on 2026-12-27. They contain 30 samples across BC0 and BC1; the final reported channel is BC1 375 with calculated nominal downlink 1948.75 MHz and raw signal indicator 0. BC0 nominal frequency is correctly withheld.

Both HTML examples are static reports with local filtering, not live streaming interfaces. Recorded device telemetry is distinct from the synthetic/replayed demo. Agreement among diagnostic fields does not make them physically independent RF measurements or establish actual RF reception, network registration, or RF silence.

## Historical bench observations

These observations predate integrated V1 hardware acceptance and remain separate research evidence. The later packaged V1 test recorded different channel values, as documented in the acceptance record; it does not retroactively reverify the earlier session.

| Evidence | Result |
| --- | --- |
| Linux USB device | 19d2:fff1, option driver |
| QCDM interfaces | USB interface 01 and 03; historically ttyUSB1/3 |
| Standard AT port | historically ttyUSB0; CSQ 99,99 (unknown) |
| Snapshot and station | 30/30 matching channel 425 in historical bench session |
| Vendor status | channel candidate correlated; signal indicator observed 0 |
| Nominal BC1 RX frequency | 1951.25 MHz for channel 425, calculated only |
| Vendor engineering commands | BAD_CMD; excluded from V1 |

The modem reported CDMA/EVDO support and Qualcomm firmware from 2008. The monitor does not establish that its hardware receives at the calculated frequency. A raw signal indicator of 0 is not a calibrated power reading.

## Architecture

```mermaid
flowchart LR
    A[USB QCDM or offline fixture] --> B[Allowlisted transport]
    B --> C[HDLC framing and CRC validation]
    C --> D[Strict payload parsers]
    D --> E[Channel consistency and nominal mapping]
    E --> F[CLI / CSV]
    E --> G[Offline HTML dashboard]
```

## Test automation

```bash
python -m unittest discover -s tests -v
```

Optional pytest runner: `python -m pip install -e ".[test]"`, then `python -m pytest -q`. CI configuration executes the suite on Windows and Linux. The offline test suite has no hardware dependency.

## Hardware acceptance (Linux only)

See [hardware-acceptance.md](docs/hardware-acceptance.md) before using live mode. Only USB QCDM interfaces 01/03 of VID:PID 19d2:fff1 are allowed. Live mode requires explicit confirmation, exclusive serial access, and an inactive ModemManager. No configuration or firmware changes are sent. The modem's own radio behavior is not controlled by this app; use only in an authorized lab with verified TX isolation if RF silence is required.

## Portfolio highlights

- USB device enumeration and interface verification; binary protocol reconstruction.
- CRC/escaping, defensive length validation, failure-path testing.
- Cross-checking diagnostic fields and withholding unsupported nominal frequency results.
- Hardware-independent tests, replayable demo, reviewed derived telemetry exports, Windows/Linux CI.
- Reusable separation of protocol, transport, data model and reporting.

See [protocol notes](docs/protocol.md), [test report](docs/test-report.md), and [hardware acceptance](docs/hardware-acceptance.md).

## Research and Educational Purpose

This project demonstrates diagnostic framing, defensive parsing, test automation, and reporting for research and education. Demo CSV records use `source=demo`; the included HTML is labeled **OFFLINE DEMO**. Snapshot and station fixtures are reconstructed, and the vendor fixture replays one historical response. Matching demo values validate the software pipeline, not RF reception, signal accuracy, or a new capture. Nominal frequency is calculated from reported channel values; the raw signal indicator is not calibrated dBm.

## Responsible Use and Disclaimer

Use live mode only with equipment you own or have permission to test, in an authorized lab and in accordance with applicable rules. Diagnostic polling does not control the modem's autonomous radio behavior. Receive-only operation, RF silence, and TX isolation have **not** been verified. This project provides no spectrum analysis, calibrated RF measurements, or arbitrary frequency tuning. Integrated hardware acceptance establishes the diagnostic processing and export workflow for the tested setup; it does not establish actual RF reception or network registration.

The software is provided as-is under the MIT License, without warranty. Users are responsible for their setup and use. Review [hardware acceptance](docs/hardware-acceptance.md) before connecting hardware and [SECURITY.md](SECURITY.md) before sharing reports or reporting vulnerabilities.

## Third-Party Intellectual Property

ZTE, Qualcomm, and other third-party names and trademarks belong to their respective owners. References identify tested equipment and protocol context; they imply no affiliation or endorsement. The MIT License covers the original project material and grants no rights to third-party firmware, drivers, connection managers, or other vendor assets. Dependencies retain their own licenses.

No proprietary vendor binaries, installers, firmware images, NV backups, subscriber/equipment IDs, or raw station captures are included. Obtain any required vendor software separately through authorized sources. Do not add proprietary assets or sensitive device captures to this repository. The small documented vendor response fixture contains diagnostic values and is distinguished from reconstructed demo packets in [protocol notes](docs/protocol.md).

## License

Copyright (c) 2026 Artem Meleshko. Licensed under the [MIT License](LICENSE).

See [CHANGELOG.md](CHANGELOG.md) for the initial V1 release record.
