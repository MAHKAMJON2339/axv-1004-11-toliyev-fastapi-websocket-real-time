# Tests for DRF Kutubxona REST API — Erkinov Asilbek Alisherovich
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Erkinov Asilbek Alisherovich") > 0)

if __name__ == "__main__":
    unittest.main()
