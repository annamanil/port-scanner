import unittest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from scanner_threaded import scan_port

class TestScanner(unittest.TestCase):
    def test_closed_port(self):
        # Port 9 is rarely open on localhost
        result = scan_port("127.0.0.1", 9)

    def test_invalid_host(self):
        # Should not crash on bad input
        try:
            scan_port("999.999.999.999", 80)
        except Exception as e:
            self.fail(f"scan_port raised an exception on invalid IP: {e}")

if __name__ == "__main__":
    unittest.main()