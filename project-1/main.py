from fastapi import FastAPI, HTTPException


app = FastAPI()


@app.get("/")
def get_root():
    return {"message": "hello from root"}


@app.get("/home")
def get_homedata():
    return {"message": "hello from home"}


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


