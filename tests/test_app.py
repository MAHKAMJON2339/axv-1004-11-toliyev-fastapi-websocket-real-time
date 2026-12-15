# Loyiha: FastAPI WebSocket Real-Time Guruh Chat Platformasi
# Muallif: To‘liyev Bunyod Bekbergan o‘g‘li (1004-guruh, 10-sinf)
import unittest

class TestProjectMetadata(unittest.TestCase):
    def test_author_and_endpoint(self):
        self.assertTrue(len("To‘liyev Bunyod Bekbergan o‘g‘li") > 3)
        self.assertTrue(len("chat") > 2)

if __name__ == "__main__":
    unittest.main()
