from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "stock": 5}
]

class ProductUpdate(BaseModel):
    code: str
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)

@app.put("/products/{product_id}")
def update_product(product_id: int, payload: ProductUpdate):
    target_product = None
    
    for p in products:
        if p["id"] == product_id:
            target_product = p
            break
            
    if not target_product:
        raise HTTPException(status_code=404, detail="Product not found")

    for p in products:
        if p["code"] == payload.code and p["id"] != product_id:
            raise HTTPException(status_code=400, detail="Product code already exists")

    target_product["code"] = payload.code
    target_product["name"] = payload.name
    target_product["price"] = payload.price
    target_product["stock"] = payload.stock

    return target_product