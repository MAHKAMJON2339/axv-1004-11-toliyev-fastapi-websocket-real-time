# Loyiha: DRF Kutubxona REST API — Qurbonboyeva Kumushoy Otabek
# Guruh: 1001 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="DRF Kutubxona REST API — Qurbonboyeva Kumushoy Otabek", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Qurbonboyeva Kumushoy Otabek", "domain": "books"}

@app.get("/api/books")
def list_items():
    return ITEMS

@app.post("/api/books", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
