import _sqlite3
from fastapi import FastAPI

app=FastAPI()
conn=_sqlite3.connect("test.db",check_same_thread=False)

cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXIST TEXT_BOOK(
       ID INTEGER PRIMERY KEY,
       TITLE   TEXT,
       COMPLETED TEXT
    )
""")


conn.commit()


@app.get("/")
def home():
    return{
        "message":"Db created"
    }
