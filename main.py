from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class UserCreate(BaseModel):
    email: str
    password: str

@app.post("/register")
async def register(user: UserCreate):
    return {
        "email" : user.email,
        "status" : "recieved"
    }