from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

def add_numbers(a: int, b: int):
    return a + b

@app.get("/add")
def add_endpoint(a: int, b: int):
    return {"result": add_numbers(a, b)}


def subtract_numbers(a: int, b: int):
    return a - b

@app.post("/subtract")
def subtract_endpoint(data: dict):
    a = data.get("a")
    b = data.get("b")
    if a is None or b is None:
        return {"error": "Both 'a' and 'b' are required"}
    return {"result": subtract_numbers(a, b)}

class Numbers(BaseModel):
    a: int
    b: int

@app.post("/subtract1")
def subtract_endpoint(data: Numbers):
    return {"result": data.a - data.b}

user_db = {
    1: {"name": "Alice", "age": 30},
    2: {"name": "Bob", "age": 25},
    3: {"name": "Charlie", "age": 35}
}

class User(BaseModel):
    name: str
    age: int

def user_update(user_id: int, user: User):
    if user_id in user_db:
        user_db[user_id].update(user.dict())
        return {"message": "User updated successfully", "user": user_db[user_id]}
    else:
      return {"message": "User not found"}

@app.put("/update/{user_id}")
def update_user(user_id: int, user: User):
    return user_update(user_id, user)

def delete_user(user_id: int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message": "User deleted successfully", "user_id": user_id}
    else:
        return {"message": "User not found"}

@app.delete("/delete/{user_id}")
def remove_user(user_id: int):
    return delete_user(user_id)