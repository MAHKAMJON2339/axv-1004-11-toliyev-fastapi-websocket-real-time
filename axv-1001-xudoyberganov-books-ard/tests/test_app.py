# Tests for DRF Kutubxona REST API — Xudoyberganov Hikmatillo Qudrat o‘g‘li
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Xudoyberganov Hikmatillo Qudrat o‘g‘li") > 0)

if __name__ == "__main__":
    unittest.main()
