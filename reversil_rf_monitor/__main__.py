import argparse
import sys
import time
from .monitor import collect, DemoTransport
from .report import write_csv, write_html

def main(argv=None):
    parser = argparse.ArgumentParser(description="Read-only ZTE QCDM telemetry")
    subs = parser.add_subparsers(dest="mode", required=True)
    for mode in ("demo", "live"):
        cmd = subs.add_parser(mode)
        cmd.add_argument("--samples", type=int, default=5)
        cmd.add_argument("--interval", type=float, default=.5)
        cmd.add_argument("--csv", default="output/samples.csv")
        cmd.add_argument("--html", default="output/dashboard.html")
        if mode == "live":
            cmd.add_argument("--port", required=True)
            cmd.add_argument("--confirm-device", action="store_true")
    args = parser.parse_args(argv)
    if not 1 <= args.samples <= 10000 or not 0 <= args.interval <= 3600:
        parser.error("samples must be 1..10000 and interval 0..3600")
    transport = None
    samples = []
    interrupted = False
    try:
        if args.mode == "demo":
            transport = DemoTransport()
        else:
            from .transport import SerialTransport
            transport = SerialTransport(args.port, args.confirm_device)
        for i in range(args.samples):
            s = collect(transport, args.mode)
            samples.append(s)
            print(f"{s.source} {s.timestamp} BC={s.band} CH={s.snapshot_channel} "
                  f"station={s.station_channel} ZTE_candidate={s.zte_candidate} "
                  f"nominal_MHz={s.nominal_rx_mhz} signal_raw={s.signal_raw} "
                  f"{s.consistency} {s.error}", flush=True)
            if i + 1 < args.samples:
                time.sleep(args.interval)
    except KeyboardInterrupt:
        interrupted = True
    except (ValueError, OSError, ImportError) as exc:
        print(f"Unable to run: {exc}", file=sys.stderr)
        return 2
    finally:
        if transport is not None and hasattr(transport, "close"):
            transport.close()
    if samples:
        write_csv(args.csv, samples)
        write_html(args.html, samples)
    return 1 if interrupted or any(s.error or s.consistency != "match" for s in samples) else 0

if __name__ == "__main__":
    raise SystemExit(main())
