# Loyiha: Domen-Spetsifik Maktab AI Yordamchisi — Shuxratov Lazizbek O‘tkirbek o‘g‘li
# Guruh: G-IT25-0902 (1-son maktab) (9-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Domen-Spetsifik Maktab AI Yordamchisi — Shuxratov Lazizbek O‘tkirbek o‘g‘li", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Shuxratov Lazizbek O‘tkirbek o‘g‘li", "domain": "assistant"}

@app.get("/api/assistant")
def list_items():
    return ITEMS

@app.post("/api/assistant", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
