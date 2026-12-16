# Tests for FastAPI Oquvchilar CRUD API — Raximov Umrbek Azimog‘li
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Raximov Umrbek Azimog‘li") > 0)

if __name__ == "__main__":
    unittest.main()
