# Loyiha: Prompt Engineering CoT Studio API — Quronboyev Boburbek Baxtiyoro‘ğli
# Guruh: 1001 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Prompt Engineering CoT Studio API — Quronboyev Boburbek Baxtiyoro‘ğli", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Quronboyev Boburbek Baxtiyoro‘ğli", "domain": "prompts"}

@app.get("/api/prompts")
def list_items():
    return ITEMS

@app.post("/api/prompts", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
