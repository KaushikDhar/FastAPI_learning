from fastapi import FastAPI,Request
import time

app=FastAPI()

@app.middleware("http")
async def log_middleware(request:Request,call_next):
    start_time=time.time()

    response=await call_next(request)
    process_time=time.time()-start_time
    print(f"Processing time: {process_time * 1000:.2f} ms")
    print(process_time)    
    return response
# @app.middleware("http")
# async def  mymiddleware(request:Request,call_next):
     
#     print("Request_received")
#     response =await call_next(request) 
#     print("Response sent")
#     return response