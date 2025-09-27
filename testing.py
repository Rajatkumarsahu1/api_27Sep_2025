from fastapi import FastAPI
from pydantic import BaseModel


app=FastAPI()

user_db={
    1: {"name": "Rajat","age":27},
    2:{"name":"Sahu","age":27},
    3: {"name":"Kumar","age":27}
}


class User(BaseModel):
    name:str
    age:int


@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id]=user.dict()
        print(user_db)
        return{"message":"USer updated successfully","user":user_db[user_id]}
    else:
        return{"Message":"user not found"}
@app.delete("/user_db/data/v1/delete/{user_id}")  
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return{"message":"User deleted sucessfully"}
    else:
        return{"message":"User not found"}