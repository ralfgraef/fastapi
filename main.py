from fastapi import FastAPI
from pydantic import BaseModel, Field
from enum import Enum

items = [
    {"name": "Computer", "preis": 1000, "type": "Hardware"},
    {"name": "Monitor", "preis": 800, "type": "Hardware"},
    {"name": "Windows", "preis": 90, "type": "Software"},
    {"name": "Diablo 3", "preis": 50, "type": "Software"},
]

app = FastAPI() 

class Type(Enum):
    hardware = "hardware"
    software = "software"

class Item(BaseModel):
    name: str 
    preis: int = Field(100, gt=0, lt=10000)
    type: Type 




@app.get("/items/")
async def hello():
    return {"items": items}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"item": items[item_id]}


@app.post("/items/")
async def create_item(item: Item):
    items.append(item)
    return {"item": item} 