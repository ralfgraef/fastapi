from fastapi import FastAPI

items = [
    {"name": "Computer", "preis": 1000, "type": "Hardware"},
    {"name": "Monitor", "preis": 800, "type": "Hardware"},
    {"name": "Windows", "preis": 90, "type": "Software"},
    {"name": "Diablo 3", "preis": 50, "type": "Software"},
]

app = FastAPI() 

@app.get("/items/")
async def hello():
    return {"items": items}

@app.get("/items/{item_id}")
async def get_item(item_id: int):
    return {"item": items[item_id]}