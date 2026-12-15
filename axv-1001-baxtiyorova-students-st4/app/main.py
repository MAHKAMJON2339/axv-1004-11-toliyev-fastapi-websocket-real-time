# Loyiha: FastAPI Oquvchilar CRUD API — Baxtiyorova Muxlisa Rasul qizi
# Guruh: 1001 (10-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI Oquvchilar CRUD API — Baxtiyorova Muxlisa Rasul qizi", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Baxtiyorova Muxlisa Rasul qizi", "domain": "students"}

@app.get("/api/students")
def list_items():
    return ITEMS

@app.post("/api/students", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
