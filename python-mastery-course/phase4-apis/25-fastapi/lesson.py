# ============================================================
# TOPIC 25: FASTAPI — Modern Web APIs
# ============================================================
# FastAPI is the fastest Python web framework for building APIs.
# It uses type hints for validation and auto-generates docs.
# Install: pip install fastapi uvicorn
# ============================================================

# ------------------------------------------------------------
# 25.1 BASIC FASTAPI APP
# ------------------------------------------------------------

# Save this as main.py:
"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "q": q}
"""

# Run with: uvicorn main:app --reload
# Visit: http://localhost:8000
# Docs: http://localhost:8000/docs

# ------------------------------------------------------------
# 25.2 REQUEST HANDLING
# ------------------------------------------------------------

"""
from fastapi import FastAPI, Query, Path, Body
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

# Path parameters:
@app.get("/users/{user_id}")
def get_user(user_id: int = Path(..., description="User ID")):
    return {"user_id": user_id}

# Query parameters:
@app.get("/search/")
def search(q: str = Query(..., min_length=3), limit: int = 10):
    return {"query": q, "limit": limit}

# Request body:
class UserCreate(BaseModel):
    name: str
    email: str
    age: int
    is_active: bool = True

@app.post("/users/")
def create_user(user: UserCreate):
    return {"user": user.dict()}
"""

# ------------------------------------------------------------
# 25.3 RESPONSE MODELS
# ------------------------------------------------------------

"""
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

class UserCreate(BaseModel):
    name: str
    email: str

# Response model:
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate):
    # In real app, save to database
    return {"id": 1, "name": user.name, "email": user.email}

@app.get("/users/", response_model=List[UserResponse])
def list_users():
    return [
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob", "email": "bob@example.com"},
    ]
"""

# ------------------------------------------------------------
# 25.4 ERROR HANDLING
# ------------------------------------------------------------

"""
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id < 0:
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id}
"""

# ------------------------------------------------------------
# 25.5 DEPENDENCY INJECTION
# ------------------------------------------------------------

"""
from fastapi import FastAPI, Depends, Header

app = FastAPI()

async def verify_token(x_token: str = Header(...)):
    if x_token != "my_secret_token":
        raise HTTPException(status_code=403, detail="Invalid token")
    return x_token

@app.get("/protected/", dependencies=[Depends(verify_token)])
def protected_route():
    return {"message": "You have access!"}
"""

# ------------------------------------------------------------
# 25.6 MIDDLEWARE
# ------------------------------------------------------------

"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI()

# CORS middleware:
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Custom middleware:
@app.middleware("http")
async def add_timing(request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start
    response.headers["X-Process-Time"] = str(duration)
    return response
"""

# ------------------------------------------------------------
# 25.7 COMPLETE FASTAPI PROJECT
# ------------------------------------------------------------

# Save as fastapi_project/main.py:
"""
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime
import uvicorn

app = FastAPI(title="User API", version="1.0.0")

# Models:
class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None

class User(UserBase):
    id: int
    created_at: datetime
    is_active: bool = True

    class Config:
        orm_mode = True

# In-memory database:
users_db = {}
next_id = 1

# Endpoints:
@app.post("/users/", response_model=User, status_code=201)
def create_user(user: UserCreate):
    global next_id
    user_id = next_id
    next_id += 1

    new_user = {
        "id": user_id,
        "name": user.name,
        "email": user.email,
        "created_at": datetime.now(),
        "is_active": True
    }
    users_db[user_id] = new_user
    return new_user

@app.get("/users/", response_model=List[User])
def list_users(skip: int = 0, limit: int = 10):
    return list(users_db.values())[skip:skip+limit]

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    return users_db[user_id]

@app.put("/users/{user_id}", response_model=User)
def update_user(user_id: int, user_update: UserUpdate):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")

    user = users_db[user_id]
    if user_update.name:
        user["name"] = user_update.name
    if user_update.email:
        user["email"] = user_update.email
    return user

@app.delete("/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    if user_id not in users_db:
        raise HTTPException(status_code=404, detail="User not found")
    del users_db[user_id]

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
"""

# Run: python main.py
# Or: uvicorn main:app --reload

# ------------------------------------------------------------
# 25.8 PROJECT STRUCTURE
# ------------------------------------------------------------

# fastapi_project/
# ├── main.py              # App entry point
# ├── app/
# │   ├── __init__.py
# │   ├── models.py        # Pydantic models
# │   ├── routers/
# │   │   ├── __init__.py
# │   │   ├── users.py     # User endpoints
# │   │   └── items.py     # Item endpoints
# │   ├── database.py      # Database connection
# │   └── dependencies.py  # Shared dependencies
# ├── requirements.txt
# └── README.md

# ------------------------------------------------------------
# 25.9 DATABASE INTEGRATION (SQLAlchemy)
# ------------------------------------------------------------

"""
# pip install sqlalchemy

from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class UserDB(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
"""
