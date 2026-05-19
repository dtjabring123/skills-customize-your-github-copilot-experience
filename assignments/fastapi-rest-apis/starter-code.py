# Starter Code: Building REST APIs with FastAPI

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="FastAPI REST API Assignment")


class ItemCreate(BaseModel):
    name: str
    price: float


class Item(BaseModel):
    id: int
    name: str
    price: float


# Simple in-memory store for assignment practice.
items = {}
next_id = 1


@app.get("/")
def health_check():
    return {"message": "API is running"}


@app.get("/items")
def list_items():
    # TODO: Return all items as a list.
    return []


@app.get("/items/{item_id}")
def get_item(item_id: int):
    # TODO: Return one item by ID or raise 404 if not found.
    raise HTTPException(status_code=404, detail="Item not found")


@app.post("/items", status_code=201)
def create_item(payload: ItemCreate):
    # TODO: Create a new item, assign an ID, save it in `items`, and return it.
    return {"id": 0, "name": payload.name, "price": payload.price}


@app.put("/items/{item_id}")
def update_item(item_id: int, payload: ItemCreate):
    # TODO: Update an existing item or raise 404 if not found.
    raise HTTPException(status_code=404, detail="Item not found")


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    # TODO: Delete an existing item or raise 404 if not found.
    raise HTTPException(status_code=404, detail="Item not found")
