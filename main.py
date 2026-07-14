from fastapi import FastAPI

from app.database import Base, engine
from app.routers import student

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")

app.include_router(student.router)


@app.get("/")
def root():
    return {"message": "Student Management API is running"}
