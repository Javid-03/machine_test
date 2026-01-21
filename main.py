from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import create_engine, String, Column, Integer
from sqlalchemy.orm import Session,sessionmaker, declarative_base
from pydantic import BaseModel

DATA_BASE_URL = "sqlite:///./test.db"

engine = create_engine(DATA_BASE_URL,connect_args={"check_same_thread":False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class ContactDetails(Base):
    __tablename__ = "contactdetails"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    message = Column(String)


class Details(BaseModel):
    name : str
    email: str
    message :str

Base.metadata.create_all(bind= engine)

app = FastAPI()


@app.post("/details")
def collect_details(data: Details,db: Session = Depends(get_db)):
    contact_data = db.add(ContactDetails(**data.dict()))
    db.commit()
    # db.refresh(contact_data)
    return contact_data