"""Linux-only guarded hardware transport."""
from pathlib import Path
import subprocess
import time
from .protocol import COMMANDS, encode, ProtocolError

def verify_port(port, sys_root=Path("/sys/class/tty")):
    path = Path(port)
    if not path.is_absolute() or path.parent != Path("/dev") or not path.name.startswith("ttyUSB"):
        raise ValueError("use /dev/ttyUSBn on Linux")
    node = (Path(sys_root) / path.name / "device").resolve(strict=True)
    interface = None
    for parent in (node, *node.parents):
        if interface is None and (parent / "bInterfaceNumber").is_file():
            interface = (parent / "bInterfaceNumber").read_text().strip().lower()
        if (parent / "idVendor").is_file() and (parent / "idProduct").is_file():
            vid = (parent / "idVendor").read_text().strip().lower()
            pid = (parent / "idProduct").read_text().strip().lower()
            if (vid, pid, interface) == ("19d2", "fff1", "01") or (vid, pid, interface) == ("19d2", "fff1", "03"):
                return
            break
    raise ValueError("not a verified ZTE 19d2:fff1 QCDM interface 01/03")

class SerialTransport:
    def __init__(self, port, confirmed=False, timeout=2):
        if not confirmed:
            raise ValueError("explicit --confirm-device required")
        verify_port(port)
        try:
            result = subprocess.run(["systemctl", "is-active", "ModemManager"],
                                    capture_output=True, text=True, timeout=3)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise ValueError("cannot verify ModemManager is stopped") from exc
        if result.stdout.strip() not in {"inactive", "failed", "unknown"}:
            raise ValueError("stop ModemManager before opening the DIAG port")
        import serial
        self.port = serial.Serial(port=None, baudrate=115200, timeout=.2,
                                  write_timeout=timeout, exclusive=True,
                                  rtscts=False, dsrdtr=False, xonxoff=False)
        self.port.port = port
        self.port.dtr = False
        self.port.rts = False
        self.port.open()
        self.timeout = timeout
    def query(self, name):
        request = COMMANDS[name]
        self.port.reset_input_buffer()
        self.port.write(encode(request))
        self.port.flush()
        deadline = time.monotonic() + self.timeout
        raw = bytearray()
        while time.monotonic() < deadline:
            byte = self.port.read(1)
            if not byte:
                continue
            if byte == b"\x7e":
                if raw:
                    return bytes(raw) + byte
                continue
            raw.extend(byte)
            if len(raw) > 2048:
                raise ProtocolError("frame exceeds limit")
        raise TimeoutError("no complete response")
    def close(self):
        self.port.close()
