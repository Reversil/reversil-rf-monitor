# Hardware acceptance - PASS

Integrated packaged V1 acceptance passed on 2026-12-27. Platform, execution, restoration, and manual browser results below were supplied and confirmed by the project owner. The actual CSV/HTML artifacts were independently inspected during documentation finalization; this workspace did not repeat the physical run.

## Test platform

| Item | Value |
| --- | --- |
| Host | Reversil Atom / eMachines |
| OS | Debian 13 |
| Python / PySerial | 3.13.5 / 3.5 |
| DUT | ZTE AC2726 |
| USB VID:PID | 19d2:fff1 |
| Enumeration | Five USB serial interfaces |
| Tested QCDM port | Interface 01, `/dev/ttyUSB1` |
| Software regression on physical host | 33 passed, 0 failures, 0 skipped in 0.090 seconds |

## Integrated V1 result

The actual packaged V1 ran in live mode for 30 diagnostic samples with a configured interval of 0.5 seconds. Snapshot/station channels agreed in 30/30 samples, and the vendor candidate correlated in all 30. There were zero query errors, exit code 0, and successful CSV and HTML exports. ModemManager was restored to active after the test.

| Reported band/channel | Samples |
| --- | ---: |
| BC1 / 50 | 1 |
| BC1 / 1050 | 1 |
| BC0 / 283 | 2 |
| BC1 / 1100 | 1 |
| BC1 / 1175 | 1 |
| BC1 / 350 | 1 |
| BC1 / 375 | 23 |
| Total | 30 |

Final reported channel: BC1 375. Final nominal downlink: **1948.75 MHz**, calculated rather than measured. Raw signal indicator: **0** throughout, not calibrated dBm. Both BC0 records correctly omit nominal frequency because BC0 mapping is unsupported.

The [recorded CSV](../examples/live-hardware.csv) and [recorded HTML](../examples/live-hardware.html) are unchanged copies of `output/live.csv` and `output/live.html`. CSV contains 30 records plus its header; all source values are `live`. HTML is labeled **DEVICE TELEMETRY**. The owner manually verified browser rendering and the error/non-matching filter, which showed **0 samples shown**. The HTML is a static report with filtering, not a live streaming interface.

## Artifact audit

Local inspection confirmed the exact distribution above, 30/30 diagnostic field agreement/correlation, empty query-error fields, two blank BC0 nominal-frequency cells, all BC1 calculations, and row-for-row CSV/HTML correspondence. The HTML history does not contain a per-row frequency column; BC0 withholding was checked in CSV. It reports the final nominal frequency in a summary card.

Content review and scans found no subscriber/equipment identifiers, credentials, private keys, private machine paths, raw modem payloads, or proprietary binaries. UTC timestamps, reported band/channel values, raw signal, and agreement are intentional derived telemetry. Copies were verified byte-identical to the supplied artifacts. Checksums and audit scope are in [precommit-audit.md](precommit-audit.md).

## Historical research evidence

The earlier manual QCDM proof of concept recorded 30/30 snapshot/station agreement at channel 425. That research session is separate from this packaged V1 acceptance and from the reconstructed/replayed [offline demo](../examples/demo.html). The integrated test does not retroactively validate every historical interpretation or vendor-field semantic assumption.

## Reproduction procedure (Linux)

Use owned or authorized equipment in an authorized bench setup. The software cannot enforce RF silence; if required, use independently verified TX isolation or use the offline demo.

1. Confirm `lsusb` reports 19d2:fff1 and identify QCDM interface 01 or 03 using `/dev/serial/by-path/`. Do not assume tty numbering persists. This acceptance tested interface 01 only.
2. Install PySerial if needed and confirm serial-port permissions (typically the dialout group).
3. Record `systemctl is-active ModemManager`. If active and safe to interrupt its connections, stop it with `sudo systemctl stop ModemManager`.
4. Run with the verified port:

   ```bash
   python3 -m reversil_rf_monitor live --port /dev/ttyUSB1 --confirm-device --samples 30 --interval 0.5 --csv output/live.csv --html output/live.html
   ```

5. Review exit status immediately (`echo $?`), CSV and HTML. Expected: 30 samples, no query errors, and matching snapshot/station channels. Actual channels may differ from this record. The configured delay is between completed collections, not an exact sampling period.
6. Restore ModemManager if previously active: `sudo systemctl start ModemManager`. Review derived exports for privacy before sharing and disconnect the modem normally.

## Acceptance boundaries

PASS applies to the diagnostic collection/export workflow on this device and setup. Diagnostic sources are not established as physically independent RF measurements. No calibrated RSSI, actual RF reception, network registration, arbitrary frequency tuning, spectrum analysis, receive-only operation, or RF silence is established. Other firmware, interface 03, and other hardware configurations require their own acceptance. Never modify firmware, NV, network settings, or RF mode to force a particular result.
