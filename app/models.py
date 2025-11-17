from pydantic import BaseModel
from typing import Optional

class Item(BaseModel):
    title: str
    description: Optional[str] = None