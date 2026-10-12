from fastapi import FastAPI, Body
from pydantic import BaseModel, Field


app = FastAPI()


products_info = [{"name":"john", "email":"john@gmail.com", "role": "admin"},
              {"name":"boris", "email":"boris@gmail.com", "role": "customer"},
              {"name":"haris", "email":"haris@gmail.com", "role": "customer"},
              {"name":"anny", "email":"anny@gmail.com", "role": "admin"},
              {"name":"blake", "email":"blake@gmail.com", "role": "customer"}]


@app.post("/orders/{product}")
def create_order(product:str, data:dict = Body(...)):
    user_dict = {
        **data,
        "prod_id":product
    }
    products_info.append(user_dict)
    return user_dict


@app.get("/orders")
def create_order():
    return products_info


products_list = []

class Product(BaseModel):
    name: str 
    price: int
    in_stock:bool = False
    description: str | None = None


@app.post("/products/{prod}")
def create_products(prod:int, data:Product):
    prod_data = {
        **data.model_dump(),
        "Prod_id": prod
    }
    products_list.append(prod_data)
    return {"message": "Product created", "product": prod_data}


# this is pydantic model for reponse 
class responseProduct(BaseModel):
    name:str
    price:int


# pydantic automatically remove the items which were not mentioned
# in the responseProduct class
# on client - we are getting {
#   "name": "macOS",
#   "price": 320
# }
@app.get("/products" , response_model=responseProduct)
def create_order():
    return {
        "name":"macOS",
        "email":"john@gmail.com",
        "role": "laptop",
        "price": 320
    }


product_Item_list = []
# adding Fields to add constraint in the attributes
# this is pydantic model for reponse with Field constraints
# only accepted fields will be stored e.g. 
# if user is sending this {
#   "name": "bob",
#   "price": 220,
#   "role": "active" }
# only two are stored as our model accepts that two
# name and price
class product_Item(BaseModel):
    name: str = Field(min_length=3, max_length=7)
    price: int = Field(gt=0, lt=300)


@app.post("/items")
def create_items(products:product_Item):
    product_Item_list.append(products)
    return {
        "message": "successfully created",
        "product list": product_Item_list
    }
    
@app.get("/items")
def get_item():
    return product_Item_list