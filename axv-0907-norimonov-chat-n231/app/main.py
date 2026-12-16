# Loyiha: FastAPI WebSocket Real-Time Chat — Norimonov Nodirbek Muzaffar o'g'li
# Guruh: 0907 (9-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI WebSocket Real-Time Chat — Norimonov Nodirbek Muzaffar o'g'li", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Norimonov Nodirbek Muzaffar o'g'li", "domain": "chat"}

@app.get("/api/chat")
def list_items():
    return ITEMS

@app.post("/api/chat", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
