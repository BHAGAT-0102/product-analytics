from pydantic import BaseModel

# Base Schemas
class UserCreate(BaseModel):
    name: str
    location: str
    age: int

class ProductCreate(BaseModel):
    name: str
    category: str
    price: float

class InteractionCreate(BaseModel):
    user_id: int
    product_id: int
    action_type: str  # "view" or "buy"

# Response Schemas (for reading data)
class ProductResponse(ProductCreate):
    id: int
    class Config:
        orm_mode = True