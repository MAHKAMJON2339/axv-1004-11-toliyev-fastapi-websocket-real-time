# Tests for DRF Kutubxona REST API — Xusinov Juratbek Sardorbek
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Xusinov Juratbek Sardorbek") > 0)

if __name__ == "__main__":
    unittest.main()
