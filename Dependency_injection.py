from fastapi import FastAPI,Depends

app=FastAPI()

# def common_logic():
#     return{
#         "common logic implemented"
#     }

# @app.get("/home")
# def home(data=Depends(common_logic)):
#     return data

def get_current_user():
    return{
        "user":"Mohit"
    }

@app.get("/profile")
def user_profile(user=Depends(get_current_user)):
    return user

@app.get("/student_info")
def student_info(user=Depends(get_current_user)):
    return user