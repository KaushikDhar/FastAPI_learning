from fastapi import FastAPI,status, HTTPException
from pydantic import BaseModel

app=FastAPI()

@app.post("/create_user",status_code=status.HTTP_201_CREATED)

def create_user():
    return{
        "message":"User created"
    }

@app.get("/user")

def get_user():
    return{
        "Status":"Success",
        "message":"user details fetched",
        "data":{
            "name":"kaushik",
            "age":"26"
        }
    }


@app.get("/users/{User_id}")

def users(User_id:int):
    if User_id!=1:
        raise HTTPException(
            status_code=404,
            detail="user_not_found"
        )
    return{
        "id":1,
        "name":"kaushik"
    }


     
