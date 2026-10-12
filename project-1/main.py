from fastapi import FastAPI, HTTPException


app = FastAPI()


@app.get("/")
def get_root():
    return {"message": "hello from root"}


@app.get("/home")
def get_homedata():
    return {"message": "hello from home"}


@app.get("/home/features")
def get_home_data():
    return {"message": "home features"}


@app.get("/home/{data}")
def get_home_data(data):
    return {"message": f"hello from home {data}"}


users_list = ["john", "boris", "haris", "anny", "blake"]


users_info = [{"name":"john", "email":"john@gmail.com", "role": "admin"},
              {"name":"boris", "email":"boris@gmail.com", "role": "customer"},
              {"name":"haris", "email":"haris@gmail.com", "role": "customer"},
              {"name":"anny", "email":"anny@gmail.com", "role": "admin"},
              {"name":"blake", "email":"blake@gmail.com", "role": "customer"}]


@app.get("/users")
def users():
    return {"users": users_info}


@app.get("/users/{user}")
def single_user(user: int):
    if user < 0 or user >= len(users_list):
        raise HTTPException(status_code=404, detail="user does not exist")
    return {"user": users_info[user]}


@app.delete("/user/{user}")
def single_user(user: int):
    if user < 0 or user > len(users_list):
        raise HTTPException(status_code=404, detail="user does not exist")
    users_list.pop(user-1)
    return {"user": users_list}


# query parameters
@app.get("/category")
def category_product(category:str):
    return {"category name": category}


# query parameters
# url: 8000/product/search?keyword=icecream&limit=10
@app.get("/product/search")
def category_search(keyword:str, limit:int):
    return {"keyword name": keyword, "limit": limit}


products = ["keyboard", "macos-15", "macOS-16", "ipad", "visionPro"]


# path parameter and query parameter together
# url 8000/categoryname/tech/product?product_id=2
@app.get("/categoryname/{category_id}/product")
def categoryname_search(category_id:str, product_id:int):
    product_value = products[product_id:product_id + 1]
    print(product_value)
    return {"keyword name": category_id, "product": product_value}


# adding default value for query and path params
# url 8000/categoryproduct/tech/product?limit=12
# we cannot give path parameters a default value
@app.get("/categoryproduct/{category_id}/product")
def category_product(category_id:str, limit: int=10):
    return {"keyword name": category_id, "products": limit}


# optional paramters
# int | None = None is used for optional
@app.get("/categoryproduct/product")
def category_params(keyword: str | None = None):
    return {"keyword name": f"keyword {keyword}"}