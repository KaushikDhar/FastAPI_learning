from fastapi import FastAPI,HTTPException,Request
from fastapi.responses import JSONResponse
app=FastAPI()

class usernotfound(Ex):
    def __init__(self,name:str):
        self.name=name
   

@app.exception_handler(usernotfound)
def user_not_found(request:Request,exc:usernotfound):
    return JSONResponse(
        status_code=404,
        content={
            "status":"error",
            "message":"user_not_found"
        }
    )
        
@app.get("/user/{User_id}")

def user(User_id:int):
    if User_id!=1:
        raise HTTPException(
            status_code=404,
            detail="user not found"
      
        )
    return{
        "name":"Kaushik",
        "id":1
    }#
            
        

