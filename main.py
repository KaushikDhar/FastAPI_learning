from fastapi import FastAPI
from pydantic import BaseModel



app = FastAPI()

todos=[]

class Todo(BaseModel):
    id:int
    title:str
    completion_status:bool



@app.post("/todos")


def create_todo(todo:Todo):
    todos.append(todo)
    return {"msg": "todo task has been created",
            "data":todo}

@app.get("/todos")
def get_todo(todo2:Todo):
    
    return{"msg":"got the list","data":todo2}



