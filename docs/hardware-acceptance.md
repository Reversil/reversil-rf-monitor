# Hardware acceptance — pending

Run on the owned modem only, in an authorized bench setup. For a receive-only experiment, use independently verified TX isolation; the software cannot enforce RF silence. Otherwise use the offline demo.

1. Connect the USB modem to Debian 13. Confirm `lsusb` reports 19d2:fff1 and `ls -l /dev/serial/by-path/` identifies interface 01 or 03. Do not assume tty numbering persists.
2. Install pyserial via `sudo apt install python3-serial` if unavailable. Confirm your user belongs to dialout.
3. Record prior ModemManager status: `systemctl is-active ModemManager`. If active and safe to interrupt its connections, stop it: `sudo systemctl stop ModemManager`.
4. From the repository, run (example interface path; verify it first):

   ```bash
   python3 -m reversil_rf_monitor live --port /dev/ttyUSB1 --confirm-device --samples 30 --interval 0.5 --csv output/live.csv --html output/live.html
   ```

5. Review CLI exit status immediately (`echo $?`), CSV and HTML. Expected: 30 samples; no query errors; standard snapshot/station channels match. Actual channel or signal value may differ from prior session. A missing/mismatched reading must not be interpreted as a measured frequency.
6. Restore ModemManager if it was active previously: `sudo systemctl start ModemManager`. Save only derived data intended for sharing. Disconnect modem normally.

## Acceptance record
- Historical QCDM manual PoC: PASS (30/30 channel agreement).
- Packaged software offline run: PASS.
- Packaged V1 against physical modem: NOT RUN.
- Verified RF silence: NOT VERIFIED; not a V1 claim.

Complete the actual hardware test before marking hardware acceptance passed. Never modify firmware, NV, network settings or RF mode to force a particular result.
