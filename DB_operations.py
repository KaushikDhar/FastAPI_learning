from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base,session
from sqlalchemy import Column, Integer, String
from fastapi import FastAPI, Depends

app=FastAPI()
DATABASE_URL = "sqlite:///example.db"  # Replace with your database URL

engine = create_engine(DATABASE_URL,
                       connect_args={"check_same_thread": False}
                       )
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

base = declarative_base()

class todo(base):
    __tablename__ = "todo"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    completed = Column(String, index=True)


base.metadata.create_all(bind=engine)    

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home(db: session = Depends(get_db)):
    return {
        "message": "Database created and connected successfully"
    }        