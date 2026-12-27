# Protocol evidence and assumptions

The protocol was investigated on a locally owned ZTE AC2726 using Linux USB serial and static inspection of the original ZTEMT connection manager. No original proprietary binary is distributed.

## Framing
CRC-16/X25, initial 0xffff, reflected polynomial 0x8408, final XOR 0xffff; checksum little-endian. Escape 0x7d and 0x7e with 0x7d and XOR 0x20. End delimiter 0x7e. An optional leading delimiter is tolerated. Known requests: version 00 78 f0 7e; ZTE status 4b 65 00 00 8c 16 7e.

## Supported query payloads (zero-based offsets, CRC excluded)

| Request | Payload length | Interpretation |
|---|---:|---|
| 63 | 36 | band[30], channel LE16[31:33], mode[33], state[34], substate[35] |
| 0C | 48 | station channel LE16[34:36]; other fields intentionally ignored |
| 4B 65 00 00 | 14 | channel candidate LE16[9:11], vendor signal indicator[12] |

Snapshot and station channel fields matched for 30 historical samples, channel 425. The vendor field correlated with both; its semantic meaning is not independently confirmed. Vendor signal byte offset was identified by static inspection of CDMCommon::GetSignalStrength / CDMCmdQuerySignal / CStatusCmd. Units and dynamic behavior are not validated. 0 is a raw value, missing response is null.

Separately, the integrated packaged V1 hardware test on 2026-12-27 recorded 30/30 snapshot/station agreement and vendor candidate correlation across the reported BC0/BC1 channels in the [acceptance record](hardware-acceptance.md). This extends observed diagnostic correlation, not confirmed vendor semantics. The diagnostic sources are not established as physically independent RF measurements. The preserved [CSV](../examples/live-hardware.csv) and [HTML](../examples/live-hardware.html) contain derived recorded telemetry, not raw modem packets; the HTML is a static report.

BC1 nominal downlink calculation for channels 0–1199: 1930 + 0.05 × channel MHz. Unsupported bands and mismatched standard channel fields yield no nominal frequency. This calculation does not measure physical RF reception.

A captured vendor frame, containing no equipment ID, is included in the demo:
`4b 65 00 00 05 00 00 01 01 a9 01 00 00 00 ee e3 7e`.
The demo snapshot and station frames are synthetic reconstructions from observed channel/band fields, not full raw captures. Repeated demo values are not newly measured data.

Rejected commands: 4B 6E engineering commands returned valid 0x13 BAD_CMD on both DIAG interfaces. These commands are not part of the live request whitelist. No unsupported command guessing.

## Limitations
Strict observed lengths may reject other firmware revisions. The host polls diagnostics only; the modem may initiate RF activity itself. No verified TX isolation, calibrated RSSI/Ec/Io, IQ, arbitrary tuning, firmware access or spectrum analysis.
