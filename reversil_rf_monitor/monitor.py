from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from .protocol import COMMANDS, encode, decode, response, ProtocolError

@dataclass(frozen=True)
class Sample:
    timestamp: str
    source: str
    band: int | None = None
    snapshot_channel: int | None = None
    station_channel: int | None = None
    zte_candidate: int | None = None
    nominal_rx_mhz: float | None = None
    signal_raw: int | None = None
    consistency: str = "unavailable"
    error: str = ""

def u16(data, offset):
    return int.from_bytes(data[offset:offset+2], "little")

def nominal_rx(band, channel):
    # Nominal BC1 PCS downlink only, not a measured RF frequency.
    if band == 1 and channel is not None and 0 <= channel <= 1199:
        return round(1930 + channel * .05, 2)
    return None

def collect(transport, source):
    values, errors = {}, []
    for name in COMMANDS:
        try:
            values[name] = response(name, transport.query(name))
        except (ProtocolError, OSError, TimeoutError) as exc:
            errors.append(f"{name}: {exc}")
    a, b, c = (values.get(k) for k in COMMANDS)
    band = a[30] if a else None
    ch = u16(a, 31) if a else None
    station = u16(b, 34) if b else None
    zte = u16(c, 9) if c else None
    consistency = ("unavailable" if ch is None or station is None else
                   "match" if ch == station else "mismatch")
    return Sample(datetime.now(timezone.utc).isoformat(timespec="milliseconds"), source,
                  band, ch, station, zte,
                  nominal_rx(band, ch) if consistency == "match" else None,
                  c[12] if c else None, consistency, "; ".join(errors))

class DemoTransport:
    """Reconstructed snapshot/station, captured ZTE frame; no hardware."""
    def query(self, name):
        if name == "snapshot":
            payload = bytearray(36)
            payload[0] = 0x63
            payload[30:36] = bytes.fromhex("01 a9 01 04 05 00")
            return encode(payload)
        if name == "station":
            payload = bytearray(48)
            payload[0] = 0x0c
            payload[34:36] = b"\xa9\x01"
            return encode(payload)
        if name == "zte":
            return bytes.fromhex("4b 65 00 00 05 00 00 01 01 a9 01 00 00 00 ee e3 7e")
        raise ValueError("not allowlisted")
