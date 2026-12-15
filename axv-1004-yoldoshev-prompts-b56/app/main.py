# Loyiha: Prompt Engineering CoT Studio API — Yo‘ldoshev Suhrob San’at o‘g‘li
# Guruh: 1004 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Prompt Engineering CoT Studio API — Yo‘ldoshev Suhrob San’at o‘g‘li", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Yo‘ldoshev Suhrob San’at o‘g‘li", "domain": "prompts"}

@app.get("/api/prompts")
def list_items():
    return ITEMS

@app.post("/api/prompts", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
