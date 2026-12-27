import csv
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch, Mock
from reversil_rf_monitor.protocol import crc16, encode, decode, response, ProtocolError, COMMANDS
from reversil_rf_monitor.monitor import DemoTransport, collect, nominal_rx
from reversil_rf_monitor.report import write_csv, write_html
from reversil_rf_monitor.transport import verify_port, SerialTransport
from reversil_rf_monitor.__main__ import main

class ProtocolTests(unittest.TestCase):
    def test_crc_reference(self):
        self.assertEqual(crc16(b"123456789"), 0x906e)
    def test_version_request(self):
        self.assertEqual(encode(b"\0").hex(), "0078f07e")
    def test_zte_request(self):
        self.assertEqual(encode(COMMANDS["zte"]).hex(), "4b6500008c167e")
    def test_escape_roundtrip(self):
        data = bytes(range(256))
        self.assertEqual(decode(encode(data)), data)
    def test_leading_flags(self):
        self.assertEqual(decode(b"\x7e\x7e" + encode(b"x")), b"x")
    def test_crc_mismatch(self):
        with self.assertRaisesRegex(ProtocolError, "CRC"):
            decode(b"\x01" + encode(b"\0")[1:])
    def test_incomplete(self):
        with self.assertRaisesRegex(ProtocolError, "incomplete"):
            decode(b"\x01")
    def test_truncated(self):
        with self.assertRaisesRegex(ProtocolError, "truncated"):
            decode(b"\x7e")
    def test_invalid_escape(self):
        with self.assertRaisesRegex(ProtocolError, "escape"):
            decode(b"\x7d\x01\x7e")
    def test_dangling_escape(self):
        with self.assertRaisesRegex(ProtocolError, "escape"):
            decode(b"\x7d\x7e")
    def test_internal_delimiter(self):
        with self.assertRaisesRegex(ProtocolError, "delimiter"):
            decode(b"\x01\x7e\x01\x7e")
    def test_bad_cmd(self):
        with self.assertRaisesRegex(ProtocolError, "0x13"):
            response("zte", bytes.fromhex("13 4b 6e 01 00 d7 bc 7e"))
    def test_wrong_response(self):
        with self.assertRaisesRegex(ProtocolError, "unexpected response"):
            response("zte", encode(b"\x63"))
    def test_length(self):
        with self.assertRaisesRegex(ProtocolError, "length"):
            response("snapshot", encode(b"\x63" * 35))
    def test_captured_zte(self):
        a = response("zte", DemoTransport().query("zte"))
        self.assertEqual((int.from_bytes(a[9:11],"little"),a[12]), (425,0))
    def test_whitelist(self):
        self.assertEqual(set(COMMANDS), {"snapshot","station","zte"})

class MonitorTests(unittest.TestCase):
    def test_demo(self):
        s = collect(DemoTransport(), "demo")
        self.assertEqual((s.band,s.snapshot_channel,s.station_channel,s.zte_candidate), (1,425,425,425))
        self.assertEqual((s.nominal_rx_mhz,s.signal_raw,s.consistency,s.error), (1951.25,0,"match",""))
    def test_unknown_frequency(self):
        self.assertIsNone(nominal_rx(0, 425))
        self.assertIsNone(nominal_rx(1, 1200))
        self.assertIsNone(nominal_rx(1, None))
    def test_frequency_edges(self):
        self.assertEqual(nominal_rx(1, 0),1930)
        self.assertEqual(nominal_rx(1,1199),1989.95)
    def test_mismatch(self):
        class T(DemoTransport):
            def query(self,name):
                if name == "station":
                    data=bytearray(48);data[0]=12;data[34:36]=b"\x01\x00"
                    return encode(data)
                return super().query(name)
        s=collect(T(),"demo")
        self.assertEqual(s.consistency,"mismatch")
        self.assertIsNone(s.nominal_rx_mhz)
    def test_timeout(self):
        class T(DemoTransport):
            def query(self,name):
                if name == "zte": raise TimeoutError("test timeout")
                return super().query(name)
        s=collect(T(),"demo")
        self.assertIsNone(s.signal_raw)
        self.assertIn("timeout",s.error)
        self.assertEqual(s.consistency,"match")
    def test_corrupt_snapshot(self):
        class T(DemoTransport):
            def query(self,name):
                if name == "snapshot": return b"\x63\x00\x00\x7e"
                return super().query(name)
        s=collect(T(),"demo")
        self.assertEqual(s.consistency,"unavailable")
        self.assertIsNone(s.nominal_rx_mhz)
        self.assertIn("CRC",s.error)
    def test_missing_signal(self):
        class T(DemoTransport):
            def query(self,name):
                if name=="zte": return encode(COMMANDS[name])
                return super().query(name)
        s=collect(T(),"demo")
        self.assertIsNone(s.signal_raw)
        self.assertIn("length",s.error)
    def test_zero_not_missing(self):
        self.assertEqual(collect(DemoTransport(),"demo").signal_raw,0)
    def test_report(self):
        with TemporaryDirectory() as d:
            s=collect(DemoTransport(),"demo")
            c,h=Path(d)/"a.csv",Path(d)/"a.html"
            write_csv(c,[s]);write_html(h,[s])
            with c.open() as f: row=next(csv.DictReader(f))
            self.assertEqual(row["nominal_rx_mhz"],"1951.25")
            self.assertEqual(row["signal_raw"],"0")
            self.assertNotIn("esn",row)
            self.assertIn("OFFLINE DEMO",h.read_text())
            self.assertIn("not dBm",h.read_text())
    def test_cli_demo(self):
        with TemporaryDirectory() as d:
            c,h=Path(d)/"a.csv",Path(d)/"a.html"
            self.assertEqual(main(["demo","--samples","3","--interval","0","--csv",str(c),"--html",str(h)]),0)
            with c.open() as f: self.assertEqual(len(list(csv.DictReader(f))),3)
    def test_no_confirmation(self):
        with patch("reversil_rf_monitor.transport.verify_port") as verify:
            with self.assertRaisesRegex(ValueError,"confirm"):
                SerialTransport("/dev/ttyUSB1")
            verify.assert_not_called()
    def test_serial_transport_query(self):
        t=SerialTransport.__new__(SerialTransport)
        t.port=Mock()
        t.timeout=1
        frame=DemoTransport().query("zte")
        t.port.read.side_effect=[bytes([x]) for x in b"\x7e"+frame]
        self.assertEqual(t.query("zte"),frame)
        t.port.write.assert_called_once_with(encode(COMMANDS["zte"]))
    def test_serial_transport_rejects_unlisted(self):
        t=SerialTransport.__new__(SerialTransport)
        t.port=Mock()
        with self.assertRaises(KeyError): t.query("write_nv")
        t.port.write.assert_not_called()
    def test_serial_transport_timeout(self):
        t=SerialTransport.__new__(SerialTransport)
        t.port=Mock()
        t.port.read.return_value=b""
        t.timeout=0
        with self.assertRaises(TimeoutError): t.query("zte")
    def test_active_modemmanager_blocks_open(self):
        with patch("reversil_rf_monitor.transport.verify_port"), patch("reversil_rf_monitor.transport.subprocess.run") as run:
            run.return_value.stdout="active\n"
            with self.assertRaisesRegex(ValueError,"ModemManager"):
                SerialTransport("/dev/ttyUSB1",True)
    def test_non_tty(self):
        with self.assertRaises(ValueError):
            verify_port("/dev/sda")
    @unittest.skipUnless(sys.platform.startswith('linux'), 'Linux sysfs only')
    def test_sysfs_identity(self):
        with TemporaryDirectory() as d:
            root=Path(d); usb=root/"usb"; iface=usb/"interface"; dev=iface/"port"
            dev.mkdir(parents=True)
            (usb/"idVendor").write_text("19d2")
            (usb/"idProduct").write_text("fff1")
            (iface/"bInterfaceNumber").write_text("01")
            tty=root/"ttyUSB1";tty.mkdir()
            (tty/"device").symlink_to(dev)
            verify_port("/dev/ttyUSB1",root)
            (iface/"bInterfaceNumber").write_text("00")
            with self.assertRaises(ValueError): verify_port("/dev/ttyUSB1",root)
            (iface/"bInterfaceNumber").write_text("03")
            (usb/"idProduct").write_text("fff5")
            with self.assertRaises(ValueError): verify_port("/dev/ttyUSB1",root)
