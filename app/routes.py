from fastapi import APIRouter, HTTPException
from app.database import db
from app.models import Item
from bson.objectid import ObjectId

router = APIRouter(prefix="/api")

# GET all items
@router.get("/items")
async def get_items():
    items = []
    cursor = db["items"].find()
    async for doc in cursor:
        doc["_id"] = str(doc["_id"])
        items.append(doc)
    return items

# GET item by ID
@router.get("/items/{item_id}")
async def get_item(item_id: str):
    item = await db["items"].find_one({"_id": ObjectId(item_id)})
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    item["_id"] = str(item["_id"])
    return item

# CREATE item
@router.post("/items")
async def create_item(item: Item):
    new_item = item.dict()
    result = await db["items"].insert_one(new_item)
    return {"id": str(result.inserted_id)}

# DELETE item
@router.delete("/items/{item_id}")
async def delete_item(item_id: str):
    result = await db["items"].delete_one({"_id": ObjectId(item_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"message": "Item deleted"}

# UPDATE item
@router.put("/items/{item_id}")
async def update_item(item_id: str, item: Item):
    result = await db["items"].update_one(
        {"_id": ObjectId(item_id)},
        {"$set": item.dict()}
    )
    if result.modified_count == 0:
        raise HTTPException(status_code=404, detail="Item not updated")
    return {"message": "Item updated"}