from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],    
    allow_headers=["*"],
)

@app.get("/products")
def get_products():
    return [
        {"name": "Laptop", "price": 70000},
        {"name": "Mobile", "price": 20000},
        {"name": "Tablet", "price": 30000},
    ]

@app.get("/welcome")
def get_welcome():
    return "welcome to DBMS"
class LoginRequest(BaseModel):
    username: str
    password: str
@app.post("/login")
def login(data: LoginRequest):
    if data.username=="admin" and data.password=="admin123":
        return{
            "userstatus":1,
            "userRole":1,
            "userPendingTask":1
        }
    if data.username=="student" and data.password=="student123":
        return{
            "userstatus":1,
            "userRole":2,
            "userPendingTask":5
        }
    if data.username=="staff" and data.password=="staff123":
        return{
            "userstatus":1,
            "userRole":3,
            "userPendingTask":8
        }