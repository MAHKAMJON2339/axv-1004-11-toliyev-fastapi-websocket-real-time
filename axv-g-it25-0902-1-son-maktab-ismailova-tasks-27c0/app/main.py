# Loyiha: FastAPI TaskFlow Microservice — Ismailova Marjona Urinboy qizi
# Guruh: G-IT25-0902 (1-son maktab) (9-sinf)

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="FastAPI TaskFlow Microservice — Ismailova Marjona Urinboy qizi", version="1.0.0")
ITEMS = []

class ItemIn(BaseModel):
    title: str
    note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "author": "Ismailova Marjona Urinboy qizi", "domain": "tasks"}

@app.get("/api/tasks")
def list_items():
    return ITEMS

@app.post("/api/tasks", status_code=201)
def create_item(item: ItemIn):
    rec = {"id": len(ITEMS) + 1, **item.model_dump()}
    ITEMS.append(rec)
    return rec
