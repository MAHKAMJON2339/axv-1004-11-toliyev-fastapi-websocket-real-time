# Loyiha: Domen-Spetsifik Maktab AI Yordamchisi — Yangiboyev Sardorbek Azimboy o‘g‘li
# Guruh: 1001 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Domen-Spetsifik Maktab AI Yordamchisi — Yangiboyev Sardorbek Azimboy o‘g‘li", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Yangiboyev Sardorbek Azimboy o‘g‘li", "domain": "assistant"}

@app.get("/api/assistant")
def list_items():
    return ITEMS

@app.post("/api/assistant", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
