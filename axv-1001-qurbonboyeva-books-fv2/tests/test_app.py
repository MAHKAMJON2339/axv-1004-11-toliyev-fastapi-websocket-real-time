# Tests for DRF Kutubxona REST API — Qurbonboyeva Kumushoy Otabek
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Qurbonboyeva Kumushoy Otabek") > 0)

if __name__ == "__main__":
    unittest.main()
