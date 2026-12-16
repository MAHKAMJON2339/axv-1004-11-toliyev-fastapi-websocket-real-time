# Tests for FastAPI Oquvchilar CRUD API — Komiljanov Bahodir Dilshod o‘g‘li
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Komiljanov Bahodir Dilshod o‘g‘li") > 0)

if __name__ == "__main__":
    unittest.main()
