from fastapi import FastAPI

from pydantic import BaseModel

app = FastAPI()


class productModel(BaseModel):
    name: str
    price: int


prods_list = []


@app.get("/products", response_model=list[productModel])
def get_products():
    return  prods_list


@app.post("/products")
def create_products(prods : productModel):
    prods_list.append(prods)
    return {
        "message": "successfully added",
        "product": prods
    }