from fastapi import FastAPI
from pydantic import BaseModel
#request_body+Response_Model

app=FastAPI()
class User(BaseModel):
    name:str
    age:int
    password:int

class user_response(BaseModel):
    name:str
    age:int

@app.get("/user",response_model=user_response)

def get_user():
    return{
    "name":"Kaushik",
    "age":26,
    "password":123
    }

