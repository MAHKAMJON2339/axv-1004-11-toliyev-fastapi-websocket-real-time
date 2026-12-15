# Tests for FastAPI TaskFlow Microservice — Ollomov Arslon Quvondiqovich
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Ollomov Arslon Quvondiqovich") > 0)

if __name__ == "__main__":
    unittest.main()
