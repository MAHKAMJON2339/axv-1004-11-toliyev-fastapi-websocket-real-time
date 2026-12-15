# Loyiha: AI Code Review va AST Tahlil API — Sherimmatova Jasmina Javlonbekovna
# Guruh: 1002 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Code Review va AST Tahlil API — Sherimmatova Jasmina Javlonbekovna", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Sherimmatova Jasmina Javlonbekovna", "domain": "review"}

@app.get("/api/review")
def list_items():
    return ITEMS

@app.post("/api/review", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
