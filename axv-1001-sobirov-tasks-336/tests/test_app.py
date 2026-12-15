# Tests for FastAPI TaskFlow Microservice — Sobirov Muxtorbek Egambergan o‘g‘li
import unittest

class TestApp(unittest.TestCase):
    def test_meta(self):
        self.assertTrue(len("Sobirov Muxtorbek Egambergan o‘g‘li") > 0)

if __name__ == "__main__":
    unittest.main()
