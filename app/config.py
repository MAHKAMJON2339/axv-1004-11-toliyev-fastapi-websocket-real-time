# Loyiha: FastAPI WebSocket Real-Time Guruh Chat Platformasi
# Muallif: To‘liyev Bunyod Bekbergan o‘g‘li (1004-guruh, 10-sinf)
import os
from pathlib import Path

APP_NAME = os.getenv("APP_NAME", "FastAPI WebSocket Real-Time Guruh Chat Platformasi")
APP_AUTHOR = "To‘liyev Bunyod Bekbergan o‘g‘li"
DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "chat.db"
