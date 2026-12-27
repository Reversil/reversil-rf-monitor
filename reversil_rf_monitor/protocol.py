"""QCDM framing with strict validation; no device-write/configuration commands."""
class ProtocolError(ValueError):
    pass

COMMANDS = {"snapshot": b"\x63", "station": b"\x0c", "zte": b"\x4b\x65\x00\x00"}

def crc16(data: bytes) -> int:
    crc = 0xffff
    for byte in data:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0x8408 if crc & 1 else 0)
    return crc ^ 0xffff

def encode(data: bytes) -> bytes:
    packet = data + crc16(data).to_bytes(2, "little")
    return packet.replace(b"\x7d", b"\x7d\x5d").replace(b"\x7e", b"\x7d\x5e") + b"\x7e"

def decode(frame: bytes) -> bytes:
    if not frame.endswith(b"\x7e"):
        raise ProtocolError("incomplete frame")
    raw = frame[:-1].lstrip(b"\x7e")
    body = bytearray()
    i = 0
    while i < len(raw):
        byte = raw[i]
        if byte == 0x7e:
            raise ProtocolError("unexpected delimiter")
        if byte == 0x7d:
            i += 1
            if i >= len(raw) or raw[i] not in (0x5d, 0x5e):
                raise ProtocolError("invalid escape")
            byte = raw[i] ^ 0x20
        body.append(byte)
        i += 1
    if len(body) < 3:
        raise ProtocolError("truncated packet")
    payload, checksum = bytes(body[:-2]), int.from_bytes(body[-2:], "little")
    if crc16(payload) != checksum:
        raise ProtocolError("CRC mismatch")
    return payload

def response(name: str, frame: bytes) -> bytes:
    request = COMMANDS[name]
    data = decode(frame)
    if data[0] in (0x13, 0x14, 0x15, 0x16, 0x18):
        raise ProtocolError(f"DIAG error 0x{data[0]:02x}")
    if not data.startswith(request):
        raise ProtocolError("unexpected response")
    expected = {"snapshot": 36, "station": 48, "zte": 14}[name]
    if len(data) != expected:
        raise ProtocolError(f"unexpected {name} payload length")
    return data
