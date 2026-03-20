"""
Simple Python Backend Server with POST APIs
Built with FastAPI
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Simple Backend API",
    description="A demo backend server with POST endpoints",
    version="1.0.0"
)

# Pydantic models for request validation
class UserRegistration(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Message(BaseModel):
    sender: str
    receiver: str
    text: str

class Calculation(BaseModel):
    operation: str  # "add", "subtract", "multiply", "divide"
    values: List[float]

# In-memory storage (for demo purposes)
users_db = []
messages_db = []

@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "message": "Simple Backend Server is running",
        "endpoints": {
            "POST /register": "Register a new user",
            "POST /login": "Login a user",
            "POST /message": "Send a message",
            "POST /calculate": "Perform calculations"
        }
    }

@app.post("/register")
async def register_user(user: UserRegistration):
    """Register a new user"""
    # Check if username already exists
    for existing_user in users_db:
        if existing_user["username"] == user.username:
            raise HTTPException(status_code=400, detail="Username already exists")
    
    new_user = {
        "username": user.username,
        "email": user.email,
        "password": user.password  # In real app, hash the password!
    }
    users_db.append(new_user)
    
    return {
        "message": "User registered successfully",
        "user": {
            "username": user.username,
            "email": user.email
        },
        "total_users": len(users_db)
    }

@app.post("/login")
async def login_user(credentials: UserLogin):
    """Login a user"""
    for user in users_db:
        if user["username"] == credentials.username and user["password"] == credentials.password:
            return {
                "message": "Login successful",
                "user": {
                    "username": credentials.username,
                    "email": user["email"]
                },
                "token": "demo-jwt-token-12345"  # In real app, generate proper JWT
            }
    
    raise HTTPException(status_code=401, detail="Invalid username or password")

@app.post("/message")
async def send_message(message: Message):
    """Send a message between users"""
    new_message = {
        "sender": message.sender,
        "receiver": message.receiver,
        "text": message.text,
        "timestamp": "2023-10-01T12:00:00Z"  # In real app, use datetime.now()
    }
    messages_db.append(new_message)
    
    return {
        "message": "Message sent successfully",
        "data": new_message,
        "total_messages": len(messages_db)
    }

@app.post("/calculate")
async def calculate(calc: Calculation):
    """Perform mathematical calculations"""
    if not calc.values:
        raise HTTPException(status_code=400, detail="Values list cannot be empty")
    
    result = None
    error = None
    
    try:
        if calc.operation == "add":
            result = sum(calc.values)
        elif calc.operation == "subtract":
            result = calc.values[0]
            for val in calc.values[1:]:
                result -= val
        elif calc.operation == "multiply":
            result = 1
            for val in calc.values:
                result *= val
        elif calc.operation == "divide":
            result = calc.values[0]
            for val in calc.values[1:]:
                if val == 0:
                    raise HTTPException(status_code=400, detail="Division by zero")
                result /= val
        else:
            raise HTTPException(status_code=400, detail=f"Unsupported operation: {calc.operation}")
    except Exception as e:
        error = str(e)
        raise HTTPException(status_code=400, detail=f"Calculation error: {error}")
    
    return {
        "operation": calc.operation,
        "values": calc.values,
        "result": result,
        "count": len(calc.values)
    }

@app.get("/stats")
async def get_stats():
    """Get server statistics"""
    return {
        "total_users": len(users_db),
        "total_messages": len(messages_db),
        "server_status": "running"
    }

if __name__ == "__main__":
    print("Starting Simple Backend Server...")
    print("Server running at http://127.0.0.1:8000")
    print("API documentation at http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="127.0.0.1", port=8000)